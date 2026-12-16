
# The Effect of Digital Navigation Method on Route Memory in Young People

**Authors:** Ayaulym Serikova and Gulnar Khabibullayeva

## Revised study · stage 1

This intermediate revision prepares the data for a new cohort of **50 volunteers** (25 MAP and 25 TBT). The questionnaire, protocol, scoring and public input are ready for analysis. Run `python run_analysis.py` for the revised cohort. The notebook, `results/`, figures and manuscript sources now use this cohort. The checked-in `paper/main.pdf` and older summary CSVs still describe the **20-person pilot**.

### Check the public data

From the repository root, use a fresh Python 3.11 virtual environment. Install the dependencies and run

```bash
python -m pip install -r requirements.txt
python src/process_data.py
python -m unittest -v
```

The default command reads [frequencies.csv](data/processed/frequencies.csv) without Excel and prints group totals. In Python, use `from src.process_data import read_counts` and call `read_counts()`. Each measure is a separate sorted distribution. **Never interpret the rows as individual records.** Use the stored `habit_delta` for the paired trip difference.

- [Protocol and questionnaire](docs/methodology_card.md)
- [Data dictionary, quality checks and SHA-256](docs/data_quality.md)
- [Data flow and privacy boundary](docs/domain_model.md)

### Regenerate counts with authorized access

Keep both original workbooks outside the checkout. Replace the two example paths with local paths to the survey and key.

```bash
python src/process_data.py --responses "../private/ответы.xlsx" --key "../private/answer_key.xlsx"
```

Both options together validate and regenerate only `data/processed/frequencies.csv`. The public data support separate group comparisons. Checking original item scores and participant eligibility requires the private inputs. Never commit source workbooks or linked participant records.

### Synthetic benchmark

`python src/benchmark.py` uses `data/sample/sample_results.csv` and writes the ignored `benchmark_results.csv`. The Dockerfile also targets this demonstration. Synthetic observations are excluded from the research data.

## Historical pilot · Tasks 3–4

The following archived findings and instructions apply exclusively to the original 20 participants. The legacy workbook, scoring script, figures and notebook use a different instrument. Do not combine the two cohorts.

<details>
<summary>Show the pilot design, results, figures and legacy commands</summary>

### 1. Research Overview

This project investigates how digital navigation methods affect route memory in young people.

The experiment compares two navigation conditions:

- **TBT (baseline):** Turn-by-turn digital directions.
- **MAP:** Prior study of a digital map before walking without navigation assistance.

The research focuses on direction recall accuracy, landmark recognition accuracy, and self-reported navigation habits.

The experimental dataset contains results from 20 participants, with 10 participants in each group.

### 2. Research Questions

**RQ1:** How frequently do participants report using turn-by-turn navigation and prior digital map study for unfamiliar walking trips during the previous 30 days?

**RQ2:** Does navigation method affect direction recall accuracy after one traversal of an unfamiliar walking route?

**RQ3:** Does navigation method affect landmark recognition accuracy after one traversal of an unfamiliar walking route?

### 3. Experimental Design

The study uses a quantitative between-group experimental design.

Each participant completes one traversal of an unfamiliar walking route.

The two experimental conditions are:

- TBT: Navigation instructions are provided at predefined decision points.
- MAP: Participants study a digital map for three minutes and then walk without the map.

Route memory is assessed using:

- Five direction recall questions.
- Ten landmark recognition questions.

A standardized two-minute delay is applied before testing.

Direction recall accuracy is the primary outcome. Landmark recognition accuracy is the secondary outcome.

### 4. Data Processing and Statistical Analysis

The analysis is implemented in Python using pandas, NumPy, and Matplotlib.

The processing pipeline performs:

1. Data loading and validation.
2. Participant-level accuracy calculations.
3. Descriptive statistics.
4. Bootstrap estimation of 95% confidence intervals.
5. Between-group comparisons.
6. Scientific visualization.

Descriptive statistics include mean, median, standard deviation, and the 25th, 75th, and 95th percentiles.

Bootstrap calculations use 10,000 resamples and a fixed random seed of 42.

Group differences are calculated as:

**Difference = MAP mean - TBT mean**

Confidence intervals are estimated using the percentile bootstrap method.

### 5. Experimental Results

#### 5.1. Descriptive Statistics

| Metric | Group | N | Mean (%) | Median (%) | SD |
|---|---|---:|---:|---:|---:|
| Direction recall | TBT | 10 | 72 | 80 | 13.98 |
| Direction recall | MAP | 10 | 78 | 80 | 17.51 |
| Landmark recognition | TBT | 10 | 67 | 70 | 11.60 |
| Landmark recognition | MAP | 10 | 85 | 80 | 8.50 |

#### 5.2. Bootstrap Confidence Intervals

| Metric | Group | Mean (%) | 95% Bootstrap CI (%) |
|---|---|---:|---|
| Direction recall | TBT | 72 | [64, 80] |
| Direction recall | MAP | 78 | [68, 88] |
| Landmark recognition | TBT | 67 | [60, 74] |
| Landmark recognition | MAP | 85 | [80, 90] |

#### 5.3. Between-Group Comparisons

| Metric | MAP - TBT (percentage points) | 95% Bootstrap CI |
|---|---:|---|
| Direction recall | +6 | [-6, 20] |
| Landmark recognition | +18 | [10, 27] |

**RQ2 interpretation:** MAP participants achieved a higher mean direction recall accuracy than TBT participants. However, the confidence interval includes zero, so the results do not provide clear evidence of a difference in direction recall.

**RQ3 interpretation:** MAP participants achieved a higher mean landmark recognition accuracy. The bootstrap confidence interval for the difference excludes zero, suggesting evidence of a difference favoring MAP in this sample.

These findings should be interpreted cautiously because each group contains only 10 participants.

### 6. Navigation Habits (RQ1)

Participants reported their navigation habits over the previous 30 days.

| Navigation method | Mean trips | Median trips |
|---|---:|---:|
| Turn-by-turn navigation | 15.65 | 15 |
| Prior digital map study | 9.70 | 10.5 |

The mean paired difference was **5.95 trips**, with a 95% bootstrap confidence interval of **[2.30, 9.60] trips**.

Participants reported more frequent use of turn-by-turn navigation than prior digital map study.

This analysis describes self-reported habits and does not establish a causal effect of navigation frequency on route memory.

### 7. Scientific Visualizations

All scientific figures are available in both high-resolution PNG (300 dpi) and vector PDF formats.

#### Direction Recall Accuracy

![Direction recall with bootstrap confidence intervals](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/raw/34b946f7e683022853e9e549f865d26eba5d89a5/reports/figures/direction_recall.png)

#### Landmark Recognition Accuracy

![Landmark recognition with bootstrap confidence intervals](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/raw/34b946f7e683022853e9e549f865d26eba5d89a5/reports/figures/landmark_recognition.png)

#### Between-Group Differences

![Mean differences with bootstrap confidence intervals](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/raw/34b946f7e683022853e9e549f865d26eba5d89a5/reports/figures/group_differences.png)

#### Navigation Habits

![Paired navigation habits differences](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/raw/34b946f7e683022853e9e549f865d26eba5d89a5/reports/figures/navigation_habits.png)

### Reproducing the pilot with authorized access

Use historical revision `34b946f` separately for these commands. The pilot uses the original workbook at `data/raw/Route_Memory_Google_Forms_Results.xlsx`. Its historical commands are `python src/pilot_process_data.py` and `python src/visualize.py`. They write pilot files, including local participant scores required by `notebooks/01_data_analysis.ipynb`. Keep those scores private. The historical summary files are `bootstrap_ci.csv`, `data_quality.csv`, `descriptive_statistics.csv` and `group_comparison.csv` in `data/processed/`.

The pilot paper and `paper/verify_one_sided_tests.py` concern the post-data one-sided tests in that cohort.

</details>

## Citation

Serikova, A., & Khabibullayeva, G. (2026). *The Effect of Digital Navigation Method on Route Memory in Young People: A Comparison of Turn-by-Turn Directions and Prior Study of a Digital Map.* GitHub research repository.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
