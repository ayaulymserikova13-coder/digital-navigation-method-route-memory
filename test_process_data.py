"""Validate the public input and exercise the importer with synthetic fixtures."""

import hashlib
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src import process_data as data


def fixture():
    key = pd.Series(
        ["Налево", "Направо", "Прямо", "Налево", "Направо", "Направо", "Налево"]
        + ["Да", "Нет"] * 6,
        index=data.D + data.L,
    )
    rows = []
    for group in ("Map", "TBT"):
        for i in range(data.GROUP_SIZE):
            rows.append({
                "ID": f"fixture-{group}-{i:02d}", "Группа": group,
                "Age": 18, "Exp": 5, "TBT": i, "Map": data.GROUP_SIZE - i,
                "Согласие*": "Да", "Маршрут знаком*": "Нет", **key,
            })
    return pd.DataFrame(rows, dtype=object), key


class ImportTests(unittest.TestCase):
    def setUp(self):
        self.survey, self.key = fixture()

    def test_item_scoring(self):
        self.survey.loc[0, ["D1", "L1", "L2"]] = ["Направо", "Нет", "Да"]
        scores = data.score(self.survey, self.key.iloc[::-1])
        first = scores.iloc[0]
        self.assertEqual(first.group, "MAP")
        self.assertEqual((first.direction, first.landmark), (6, 10))
        self.assertEqual((first.hits, first.false_alarms), (5, 1))
        self.assertAlmostEqual(first.direction_pct, 600 / 7)
        self.assertAlmostEqual(first.landmark_pct, 1000 / 12)
        self.assertEqual(scores.iloc[1].landmark_pct, 100)

    def test_invalid_answers(self):
        for item, code in [("D1", "Да"), ("L12", "Нет!"), ("L1", "Yes")]:
            with self.subTest(item=item), self.assertRaisesRegex(ValueError, item):
                data.score(self.survey.assign(**{item: code}), self.key)

    def test_incomplete_key(self):
        for item in ["D7", "L12"]:
            with self.subTest(item=item), self.assertRaisesRegex(ValueError, "Incomplete"):
                data.score(self.survey, self.key.drop(item))

    def test_duplicate_or_extra_key_item(self):
        for item in ["D1", "D8"]:
            key = pd.concat([self.key, pd.Series({item: "Налево"})])
            with self.subTest(item=item), self.assertRaises(ValueError):
                data.score(self.survey, key)

    def test_key_encoding_and_composition(self):
        for item, code in [("D2", "Right"), ("D3", "Налево"),
                           ("L1", "Нет"), ("L12", ""), ("L3", None)]:
            key = self.key.copy()
            key[item] = code
            with self.subTest(item=item, code=code), self.assertRaises(ValueError):
                data.score(self.survey, key)

    def test_eligibility_ids_ranges_and_missing_data(self):
        errors = [
            ("ID", " "), ("ID", " " + self.survey.ID[1]), ("ID", None),
            ("Группа", "TBT"), ("Группа", "?"), ("Согласие*", "Нет"),
            ("Маршрут знаком*", "Да"), ("Age", 17), ("Age", 22), ("Age", 18.5),
            ("Exp", 0), ("Exp", 6), ("Exp", 1.5), ("Map", None), ("TBT", -1),
            ("Map", 1.5), ("TBT", True), ("TBT", "unknown"), ("D7", None),
            ("L12", ""),
        ]
        for field, value in errors:
            survey = self.survey.copy()
            survey.at[0, field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                data.score(survey, self.key)

    def test_workbook_layout_and_duplicate_headers(self):
        with tempfile.TemporaryDirectory() as folder:
            response = Path(folder) / "survey.xlsx"
            key = Path(folder) / "key.xlsx"
            self.survey.to_excel(response, sheet_name="Все участники", index=False)
            table = pd.DataFrame({"Item ID": [*self.key.index, "Metric"],
                                  "Correct answer (RU)": [*self.key, ""]})
            table.to_excel(key, sheet_name="Answer Key", startrow=3, index=False)
            actual = data.load(response, key)
            pd.testing.assert_frame_equal(actual, data.score(self.survey, self.key))
            duplicate = pd.concat([self.survey, self.survey[["D1"]]], axis=1)
            duplicate.to_excel(response, sheet_name="Все участники", index=False)
            with self.assertRaisesRegex(ValueError, "duplicate column"):
                data.load(response, key)

    def test_missing_column(self):
        with self.assertRaisesRegex(ValueError, "Missing"):
            data.score(self.survey.drop(columns="D7"), self.key)


class FrequencyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "frequencies.csv"
        scores = data.score(*fixture())
        data.export_counts(scores, self.path)
        self.freq = pd.read_csv(self.path)

    def test_only_marginals_and_original_paired_differences(self):
        self.assertEqual(list(self.freq), ["group", "metric", "value", "n"])
        self.assertEqual(set(self.freq.metric), set(data.LIMITS))
        self.assertNotIn("fixture", self.path.read_text())
        d = data.read_counts(self.path)
        self.assertNotIn("ID", d)
        part = d[d.group == "MAP"]
        size = data.GROUP_SIZE
        self.assertEqual(part.habit_delta.tolist(), [2 * i - size for i in range(size)])
        self.assertFalse(part.habit_delta.equals(part.TBT - part.MAP))
        self.freq.iloc[::-1].to_csv(self.path, index=False)
        pd.testing.assert_frame_equal(data.read_counts(self.path), d)

    def test_schema_groups_and_metrics(self):
        bad_tables = [
            self.freq.assign(extra=1), self.freq.query("group == 'MAP'"),
            self.freq.query("metric != 'Age'"), self.freq.replace("Age", "unknown"),
            pd.concat([self.freq, self.freq.iloc[:1]]),
        ]
        for table in bad_tables:
            table.to_csv(self.path, index=False)
            with self.assertRaises(ValueError):
                data.read_counts(self.path)

    def test_bin_integrity_and_cross_checks(self):
        for metric, column, value in [
            ("Age", "n", 0), ("Age", "n", 24), ("Age", "n", 1.5),
            ("Age", "value", 17), ("Exp", "value", 6), ("TBT", "value", -1),
            ("landmark", "value", 13), ("direction", "value", 8),
            ("hits", "value", 5), ("false_alarms", "value", 7),
            ("direction", "value", 4.5), ("habit_delta", "value", 100),
        ]:
            table = self.freq.astype(object)
            table.loc[table.index[table.metric == metric][0], column] = value
            table.to_csv(self.path, index=False)
            with self.subTest(metric=metric, value=value), self.assertRaises(ValueError):
                data.read_counts(self.path)


class PublishedDataTests(unittest.TestCase):
    def test_checksum_and_totals(self):
        digest = hashlib.sha256(data.COUNTS.read_bytes()).hexdigest()
        self.assertEqual(digest, "a7a1012185bd11d608ca8c8c9a730d842e030332132cb6ab62b2deb6528ae00d")
        self.assertIn(digest, (data.ROOT / "docs/data_quality.md").read_text(encoding="utf-8"))
        d = data.read_counts()
        self.assertEqual(d.groupby("group").size().to_dict(), {"MAP": 25, "TBT": 25})
        fields = ["direction", "landmark", "hits", "false_alarms"]
        self.assertEqual(d.groupby("group")[fields].sum().values.tolist(),
                         [[139, 248, 133, 35], [116, 212, 104, 42]])
        self.assertEqual(d[["TBT", "MAP", "habit_delta"]].mean().tolist(),
                         [15.78, 10.98, 4.80])

    def test_participant_characteristics(self):
        d = data.read_counts()
        methods = (data.ROOT / "paper/sections/02_methodology.tex").read_text(encoding="utf-8")
        for field in ["Age", "Exp", "TBT", "MAP"]:
            groups = d.groupby("group")[field]
            cells = [f"{x.mean():.2f} ({x.std():.2f})" for _, x in groups]
            self.assertIn(" & ".join(cells), methods)


if __name__ == "__main__":
    unittest.main()
