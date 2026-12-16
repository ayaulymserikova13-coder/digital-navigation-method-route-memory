"""Score the revised cohort privately or validate its public frequency table."""

import argparse
import csv
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT / "data" / "raw"
CONFIG = yaml.safe_load((ROOT / "configs" / "config.yaml").read_text(encoding="utf-8"))
COUNTS = ROOT / CONFIG["data"]["frequencies_path"]
PROTOCOL = CONFIG["protocol"]
GROUP_SIZE = CONFIG["experiment"]["participants_per_group"]
GROUPS = CONFIG["experiment"]["groups"]
D = [f"D{i}" for i in range(1, PROTOCOL["direction_decision_points"] + 1)]
L = [f"L{i}" for i in range(1, PROTOCOL["landmark_photos_total"] + 1)]
TARGETS = PROTOCOL["encountered_landmarks"]
FOILS = PROTOCOL["new_landmarks"]
DIRECTIONS = {"Налево", "Направо", "Прямо"}
RECOGNITION = {"Да", "Нет"}
FIELDS = ["ID", "Группа", "Age", "Exp", "TBT", "Map", "Согласие*", "Маршрут знаком*"]
LIMITS = {
    "Age": CONFIG["experiment"]["age_years"],
    "Exp": CONFIG["experiment"]["experience_scale"],
    "TBT": (0, None),
    "MAP": (0, None),
    "habit_delta": (None, None),
    "direction": (0, len(D)),
    "landmark": (0, len(L)),
    "hits": (0, TARGETS),
    "false_alarms": (0, FOILS),
}
COLUMNS = ["group", "metric", "value", "n"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integers(values, field):
    """Reject invalid numbers without echoing private cell contents."""
    low, high = LIMITS[field]
    require(not values.map(lambda x: isinstance(x, bool)).any(), f"Invalid {field}")
    numbers = pd.to_numeric(values, errors="coerce")
    require(numbers.notna().all() and numbers.mod(1).eq(0).all(), f"Invalid {field}")
    if low is not None:
        require(numbers.ge(low).all(), f"Below range for {field}")
    if high is not None:
        require(numbers.le(high).all(), f"Above range for {field}")
    # Excel uses floating-point numbers. Larger counts cannot round-trip reliably.
    require(numbers.between(-(2**53 - 1), 2**53 - 1).all(), f"Unsafe integer for {field}")
    return numbers.astype("int64")


def validate_key(answers):
    require(answers.index.is_unique, "Duplicate item in key")
    require(set(answers.index) == set(D + L), "Incomplete or unexpected key items")
    for items, allowed in [(D, DIRECTIONS), (L, RECOGNITION)]:
        require(answers.loc[items].isin(allowed).all(), "Invalid answer in key")
    require(answers.loc[D].eq("Прямо").sum() == PROTOCOL["straight_decisions"],
            "Wrong number of straight decisions")
    require(answers.loc[L].value_counts().to_dict() == {"Да": TARGETS, "Нет": FOILS},
            "Wrong target or foil count")


def score(survey, answers):
    """Return private participant scores. Only export_counts may publish data."""
    validate_key(answers)
    fields = FIELDS + D + L
    require(survey.columns.is_unique and set(fields) <= set(survey.columns),
            "Missing or duplicate survey columns")
    s = survey[fields].copy()
    require(not (s.isna() | s.eq("")).any().any(), "Missing survey data")
    s["ID"] = s["ID"].astype(str).str.strip()
    require(s.ID.ne("").all() and s.ID.is_unique, "Blank or duplicate ID")
    s["group"] = s["Группа"].astype(str).str.strip().str.upper()
    require(s.group.value_counts().to_dict() == dict.fromkeys(GROUPS, GROUP_SIZE),
            "Unexpected groups or allocation")
    require(s["Согласие*"].eq("Да").all(), "Consent required")
    require(s["Маршрут знаком*"].eq("Нет").all(), "Route must be unfamiliar")
    s = s.rename(columns={"Map": "MAP"})
    for name in ("Age", "Exp", "TBT", "MAP"):
        s[name] = integers(s[name], name)

    out = s[["ID", "group", "Age", "Exp", "TBT", "MAP"]].copy()
    for field, items, allowed in [
        ("direction", D, DIRECTIONS), ("landmark", L, RECOGNITION)
    ]:
        for item in items:
            require(s[item].isin(allowed).all(), f"Invalid response for {item}")
        out[field] = s[items].eq(answers.loc[items], axis="columns").sum(axis=1)
        out[field + "_pct"] = 100 * out[field] / len(items)
    for field, label in [("hits", "Да"), ("false_alarms", "Нет")]:
        items = [item for item in L if answers[item] == label]
        out[field] = s[items].eq("Да").sum(axis=1)
    require(out.landmark.eq(out.hits + FOILS - out.false_alarms).all(),
            "Recognition scoring mismatch")
    out["habit_delta"] = out.TBT - out.MAP
    return out.sort_values("ID").reset_index(drop=True)


def read_sheet(path, sheet, header, fields):
    # Read the header as data so duplicate names cannot be silently suffixed.
    table = pd.read_excel(path, sheet_name=sheet, skiprows=header - 1,
                          header=None, dtype=object, keep_default_na=False)
    require(not table.empty, f"Empty sheet: {sheet}")
    names = table.iloc[0].tolist()
    for name in fields:
        require(names.count(name) == 1, f"Missing or duplicate column: {name}")
    table.columns = names
    return table.iloc[1:][fields].copy()


def load(responses=PRIVATE / "ответы.xlsx", key=PRIVATE / "answer_key.xlsx"):
    survey = read_sheet(responses, "Все участники", 1, FIELDS + D + L)
    key_fields = ["Item ID", "Correct answer (RU)"]
    items = read_sheet(key, "Answer Key", 4, key_fields)
    # The workbook also contains a scoring legend beneath the item table.
    legend = {"", "SCORING / ОЦЕНИВАНИЕ", "Metric", "Direction Recall",
              "Landmark Recognition"}
    skip = items["Item ID"].isin(legend) & items["Correct answer (RU)"].eq("")
    answers = items.loc[~skip].set_index("Item ID")["Correct answer (RU)"]
    return score(survey, answers)


def expand_counts(freq):
    """Validate bins, then expand each metric independently in a fixed order."""
    require(list(freq.columns) == COLUMNS, "Unexpected frequency schema")
    require(set(freq.group) == set(GROUPS), "Unexpected frequency groups")
    require(not freq.duplicated(COLUMNS[:3]).any(), "Duplicate bin")
    require(freq.n.between(1, GROUP_SIZE).all() and freq.n.mod(1).eq(0).all(),
            "Invalid frequency")
    frames = []
    for group, rows in freq.groupby("group", sort=True):
        require(set(rows.metric) == set(LIMITS), "Missing or unexpected metric")
        data = {}
        for field, bins in rows.groupby("metric", sort=True):
            require(bins.n.sum() == GROUP_SIZE, f"Wrong frequency total for {field}")
            values = integers(bins.value, field)
            data[field] = values.repeat(bins.n).sort_values().tolist()
        # Only totals can be checked across distributions. Rows are unrelated.
        require(sum(data["landmark"]) == sum(data["hits"]) + FOILS * GROUP_SIZE
                - sum(data["false_alarms"]), "Recognition total mismatch")
        require(sum(data["habit_delta"]) == sum(data["TBT"]) - sum(data["MAP"]),
                "Habit total mismatch")
        frame = pd.DataFrame(data)
        frame["group"] = group
        frame["direction_pct"] = 100 * frame.direction / len(D)
        frame["landmark_pct"] = 100 * frame.landmark / len(L)
        frames.append(frame)
    return pd.concat(frames, ignore_index=True)


def export_counts(scores, path=COUNTS):
    """Write only marginal frequencies. Validate before touching existing output."""
    long = scores.melt(id_vars="group", value_vars=list(LIMITS), var_name="metric")
    freq = long.groupby(COLUMNS[:3], sort=True).size().reset_index(name="n")
    expand_counts(freq)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    freq.to_csv(path, index=False, lineterminator="\n", encoding="utf-8")


def read_counts(path=COUNTS):
    """Return sorted marginal columns. Never interpret a row as one person."""
    rows = []
    with Path(path).open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        require(next(reader, None) == COLUMNS, "Unexpected frequency schema")
        for row in reader:
            require(len(row) == len(COLUMNS), "Invalid frequency row")
            group, metric, value, n = row
            require(value.removeprefix("-").isdecimal() and n.isdecimal(),
                    "Expected integer value and frequency")
            rows.append((group, metric, int(value), int(n)))
    return expand_counts(pd.DataFrame(rows, columns=COLUMNS))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--responses", type=Path, help="Private response workbook")
    parser.add_argument("--key", type=Path, help="Private answer key workbook")
    args = parser.parse_args()
    if (args.responses is None) != (args.key is None):
        parser.error("Provide both --responses and --key or neither")
    if args.responses is not None:
        export_counts(load(args.responses, args.key))
        print("Private validation passed. Exported aggregate frequencies only.")
    counts = read_counts()
    print("Validated", COUNTS.relative_to(ROOT))
    print(counts.groupby("group")[["direction", "landmark", "hits", "false_alarms"]]
          .sum().to_string())


if __name__ == "__main__":
    main()
