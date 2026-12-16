# Revised cohort · data quality and frequency dictionary

[Public input](../data/processed/frequencies.csv) · [Study protocol and questionnaire](methodology_card.md)

SHA-256 `a7a1012185bd11d608ca8c8c9a730d842e030332132cb6ab62b2deb6528ae00d`

The input is UTF-8 CSV with LF line endings, a header and 133 occupied bins. The 450 contributions represent 50 participants across nine metrics. Each participant contributes once per metric. The separate 20-person pilot and the synthetic benchmark contribute zero observations.

## Private source audit

The response sheet `Все участники` contained 50 rows and 27 required fields. The `Answer Key` sheet uses row 4 for headings. The scorer matches `Item ID` to `Correct answer (RU)`, excluding the blank separator and the scoring legend. It checks key completeness independently of item order. The two source workbooks remained unchanged.

| Check | Observed |
|---|---|
| Nonblank unique participant identifiers | 50 of 50, zero duplicates after trimming |
| Assigned groups | 25 MAP, 25 TBT after case normalization |
| Consent and route unfamiliarity | 50 yes to consent, 50 no to familiarity |
| Missing required fields or invalid responses | 0 missing, 0 invalid across 350 direction and 600 recognition answers |
| Age, experience, trip counts | All within their scales. Both trip fields contained nonnegative whole numbers |
| Key coverage | 7 direction and 12 recognition items, zero missing or repeated items |
| Key composition | One straight continuation, six targets, six foils |
| Key encoding audit | All 19 Russian codes agreed with the English and bilingual fields. Each item had weight one |
| Exclusions and imputations | None |
| Distribution totals | 18 group–metric distributions, each with 25 contributions |

The importer stops on an invalid required value. It does not infer consent or replace missing answers with incorrect responses. A separate local recount using the English key and translated response codes matched all 133 bins. Agreement between key fields checks the coding. Verifying which objects appeared on the route would require the original stimuli and field records.

## Private field definitions

| Source field | Meaning and allowed coding |
|---|---|
| `ID` | Local record identifier used to check completeness and uniqueness. Excluded from the public table |
| `Группа` | Experimental assignment, TBT (A, active reference) or MAP (B). The source label `Map` becomes `MAP` |
| `Age`, `Exp` | Age in years and digital map experience rating |
| `TBT`, `Map` | Reported counts of unfamiliar walking trips in the preceding 30 days using the respective method. Both are collected in both groups |
| `Согласие*`, `Маршрут знаком*` | Consent must be `Да` (yes). Familiarity must be `Нет` (no). The pilot question used the opposite polarity |
| `D1`–`D7` | One choice per decision point, `Налево` (left), `Направо` (right) or `Прямо` (straight) |
| `L1`–`L12` | `Да` (yes, seen) or `Нет` (no, unseen). A yes in the key marks a target and a no marks a foil |

## Public schema

| Column | Meaning |
|---|---|
| `group` | Assigned condition, MAP or TBT |
| `metric` | One of the nine measures below |
| `value` | Integer score, characteristic or trip count in its original unit |
| `n` | Positive number of participants in this group with exactly this value of this metric |

Each triple of group, metric and value occurs once. Omitted bins have zero frequency. For example, `MAP,direction,7,3` means that three MAP participants recalled all seven directions correctly.

| Metric | Unit and permitted values |
|---|---|
| `Age` | Whole years, 18–21 |
| `Exp` | Whole rating, 1–5. The workbook does not give verbal anchors |
| `TBT` | Turn-by-turn trips in 30 days, integer ≥ 0 |
| `MAP` | Prior map study trips in 30 days, integer ≥ 0 |
| `habit_delta` | Within-person TBT trips minus MAP trips in 30 days, signed integer |
| `direction` | Correct decisions, 0–7. Multiply by 100/7 for percent correct |
| `landmark` | Correct classifications, 0–12. Multiply by 100/12 for percent correct |
| `hits` | Targets endorsed, 0–6 |
| `false_alarms` | Foils endorsed, 0–6 |

## Checks on aggregate values

| Measure | MAP | TBT |
|---|---:|---:|
| Correct directions | 139/175 | 116/175 |
| Correct landmark classifications | 248/300 | 212/300 |
| Hits | 133/150 (88.67%) | 104/150 (69.33%) |
| False alarms | 35/150 (23.33%) | 42/150 (28.00%) |
| Perfect direction scores | 3/25 | 2/25 |
| Perfect landmark scores | 2/25 | 0/25 |

For each participant, correct landmark classifications equal hits plus six minus false alarms. Public validation checks the corresponding identity on group totals. Hit rates use target presentations as the denominator and false-alarm rates use foil presentations. Accuracy contrasts use mean participant percentages, MAP minus TBT. One trial is never counted as a separate participant.

| Participant characteristic | MAP, mean (SD) | TBT, mean (SD) | Overall median [Q1, Q3] |
|---|---:|---:|---:|
| Age (years) | 19.64 (1.22) | 19.32 (1.07) | 19 [19, 21] |
| Experience (1–5) | 3.24 (1.56) | 2.72 (1.51) | 3 [1.25, 4] |
| TBT trips | 16.44 (4.23) | 15.12 (3.35) | 16 [13, 18] |
| Prior map study trips | 11.08 (2.74) | 10.88 (3.56) | 11 [9, 13] |
| Paired difference (trips) | 5.36 (5.03) | 4.24 (5.29) | 5 [3, 7.75] |

SD is the sample standard deviation. Quartiles use linear interpolation. Across all 50 participants the mean trip counts were 15.78 TBT and 10.98 MAP. The mean within-person difference was 4.80 trips. The public validator checks that the sum of paired differences equals the difference of the trip totals in each group. That identity alone cannot verify the original pairing.

## What can be reproduced

Run `python src/process_data.py` to validate the public table and `python -m unittest -v` to check the importer and the published data. The stage-one checks used Python 3.11.9, pandas 2.2.3, NumPy 2.4.6, PyYAML 6.0.2 and openpyxl 3.1.5.

`read_counts()` expands MAP first and TBT second. Within each group it sorts each metric independently in ascending order and derives `direction_pct` and `landmark_pct`. This fixes input order for resampling. **No row represents a linked participant.** The distributions support single-outcome summaries and group contrasts, including interval estimation and tests for each memory outcome. For RQ1, use the existing `habit_delta` distribution directly.

Do not subtract independently sorted trip columns, combine hits and false alarms by rank, infer correlations, fit participant-level adjusted models or match scores across outcomes. Marginal counts can include rare values. Keep them separate from identifying information. Only authorized holders of both workbooks can verify eligibility, rescore items or recheck the original pairs. No public download of the private workbooks is provided.
