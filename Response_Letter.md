# P460 · Response to reviewers

**Digital Navigation Method and Route Memory in Young Adults: Turn-by-Turn Guidance versus Prior Map Study**

Thank you for asking us to clarify what the memory tests measure, how we assessed uncertainty and which results readers can reproduce. We report 50 participants aged 18–21, with 25 in each group. All walked the same unfamiliar route of approximately 985 m in Almaty. The two experimental outcomes are direction recall (RQ2) and landmark recognition (RQ3). Navigation habits (RQ1) provide descriptive context.

The responses follow the order of the three reports. **M** denotes a major comment and **m** a minor one. **Partial** indicates that a requested detail or analysis remains unavailable. Section and figure numbers refer to the [manuscript](paper/main.pdf). The [reviewed repository snapshot](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/tree/2e9b90d025c7dccb3111d75c05efc02e289a21bc) contains the exact version discussed here.

### Evidence for the responses

- The [field protocol and questionnaire](docs/methodology_card.md) describe the two 2GIS conditions and the scoring procedure.
- The [public frequency table](data/processed/frequencies.csv) and [data dictionary](docs/data_quality.md) support reproduction of the reported statistics. Rescoring individual responses requires the private workbooks.
- The [README](README.md) gives the setup commands. Run `python run_analysis.py` to regenerate the tables and figures, then `python verify_paper.py` to check the manuscript against them. The [run log](results/run.txt) records the input checksum and software versions.
- The [verification record](docs/stage3_handoff.md) documents independent checks. A fresh run of the merged version passed 21 tests and reproduced all five CSV tables. On Windows, the files matched after standardizing line endings.

## Reviewer 1

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R1 M1 | Direction chosen after seeing data | The directional choice followed inspection of the earlier data. We therefore use exact two-sided randomization tests for the main comparisons and report upper tails only as exploratory checks. The estimates concern the 50 participants described in the paper. We did not reconstruct earlier individual scores from summaries. | II-C, III-A, Table II | Done |
| R1 M2 | Two unadjusted primary outcomes | We treat RQ2 and RQ3 as one family. The exact two-sided p-values are 0.01605 and 0.00236. Holm adjustment gives 0.01605 and 0.00472, respectively. RQ1 is descriptive. | II-C, [Table II data](results/comparisons.csv) | Done |
| R1 M3 | Power, standardized effects and replication | Hedges’ g was 0.72 for directions (95% CI 0.21–1.27) and 0.93 for landmarks (0.41–1.58). The direction estimate is less precise. The observed effects suggest 37 and 23 participants per group for replication under the stated approximation. These are provisional planning values. | Table II, III-B, IV-B | Done |
| R1 M4 | Resolution, guessing, bias and materials | Seven three-choice decisions and twelve yes/no classifications give chance accuracies of 1/3 and 1/2 under uniform guessing. Six photographs showed route landmarks and six were foils. We report score distributions, ceiling counts, hits and false alarms. We cannot verify the photograph selection procedure or presentation order. | II-B, III-A, Fig. 2, [recognition counts](results/recognition.csv) | Partial |
| R1 M5 | Participants, assignment, consent, oversight and exposure | We describe recruitment, ages, consent, shuffled assignment, the unexpected test and the two-minute rest. We tested all seven decision points. Walking times were not recorded. We cannot document gender distribution, allocation concealment, scorer blinding or test order. We make no claim of formal ethics approval or exemption. | II-A–B, Table I, Fig. 1, IV-A | Partial |
| R1 M6 | Interval coverage and reproducibility | We report BCa intervals alongside percentile intervals. Group frequency tables preserve tied scores and the original within-person habit differences. These tables reproduce the reported estimates while keeping responses private. They cannot recover associations between an individual’s outcomes. The analysis runs without the synthetic benchmark. | II-C–D, III-B, [setup](README.md), [log](results/run.txt) | Done |
| R1 M7 | Habit distribution and comparison with field studies | We provide question wording, group means and SDs, medians, quartiles and influence checks. The mean within-person difference was 4.80 trips (TBT minus MAP). The driving study found a 30.68 pp landmark advantage versus 12.00 pp here. Extra stops in the walking study measure efficiency and cannot be converted to recall accuracy. | Table I, III-C–D, [questionnaire](docs/methodology_card.md), [prior studies](docs/literature.md) | Done |
| R1 m1 | Inconsistent units | We define percentage points (pp) for differences and use percentages for accuracy. | II Measures, Table II | Done |
| R1 m2 | Inconsistent p precision | We report experimental probabilities to five decimal places. | III Experimental Outcomes, Table II | Done |
| R1 m3 | Equation citation style | We use numbered equation references together in IEEE form. | II Statistical Analysis | Done |
| R1 m4 | Instructional tone | We describe resampling by arm and resampling of paired differences in the past tense. | II Statistical Analysis | Done |
| R1 m5 | Incomplete results table | We include arm sizes, SDs, standardized effects and intervals in the outcome columns. | Table II | Done |
| R1 m6 | Contrast title and zero meaning | We removed the duplicate title and used a minus sign. The caption defines zero as equality of means. | Fig. 3 | Done |
| R1 m7 | Fractional index and unexplained marker | We ordered within-person differences, omitted indices and defined dots, diamond and interval. | Fig. 4 | Done |
| R1 m8 | Boxed workflow | The protocol now branches by assignment and rejoins at the test using arrows. | Fig. 1 | Done |
| R1 m9 | Missing protocol details in table | Table I presents group characteristics. The adjacent text gives the rest activity, the exact test, 10,000 bootstrap draws, the seed and software versions. | II-A, II-C–D, Table I | Done |
| R1 m10 | Question order | We lead with RQ2 and RQ3 and retain the original identifiers for traceability. | I Research Questions | Done |
| R1 m11 | Language artifacts | We removed language fields from all affected records. | paper/references.bib | Done |
| R1 m12 | Dense abstract | The abstract reports the two mean differences in percentage points and identifies the two-sided tests and Holm adjustment. Table II gives the detailed estimates and intervals. | Abstract, Table II | Done |

## Reviewer 2

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R2 M1 | Asymmetric tests, multiplicity and sensitivity | We use two-sided tests with Holm adjustment across the two memory outcomes. The 95% intervals describe precision for each outcome separately. They do not invert the adjusted tests. For the requested 10 per group, the approximate detectable Cohen’s d at 80% power is 1.325 at α = 0.05 and 1.484 at α = 0.025. For 25 per group these values are 0.809 and 0.896. These are pooled two-sided t approximations, not exact randomization-test power. | II-C, III-B, Table II, [sensitivity function](src/analysis.py) with n = 10 and [reported design](results/sensitivity.csv) | Done |
| R2 M2 | Coarse scores and recognition bias | Five participants reached the direction maximum and two reached the landmark maximum. Ties and ceilings can obscure differences between high scorers. MAP and TBT hit rates were 88.67% and 69.33%. False-alarm rates were 23.33% and 28.00%. We used observed rates without a signal-detection transformation or an extreme-rate correction. | II-B, III-A, Fig. 2, [rates](results/recognition.csv) | Done |
| R2 M3 | Deliberate encoding | Participants received no advance warning of the memory test. Map preview could still encourage deliberate learning. We did not measure attention, so we interpret the contrast as a comparison of complete navigation procedures. | II-A, IV-A | Done |
| R2 M4 | Allocation, ethics, demographics and route | We shuffled the participant list to allocate equal groups. We report voluntary consent, ages, the approximately 985 m outdoor route and seven decisions. We observed no deviations. Gender data and intervention records are unavailable. We cannot document a formal ethics decision. | II-A–B, Table I, Fig. 1 | Partial |
| R2 M5 | Group habits and score spread | We present means and sample SDs by arm as context, and separate score distributions with mean marks. We draw no inference of baseline imbalance. | Table I, Fig. 2, III Habits | Done |
| R2 M6 | Compare sample, delay and effect across settings | We distinguish walking, driving and virtual tasks and compare samples and delays where reported. The driving result is an accuracy contrast. The virtual result is a 0.51 change in discriminability. These quantities use different scales. Some studies lack a directly comparable delay or effect estimate. | I-A, III-D, [source comparisons](docs/literature.md) | Partial |
| R2 m1 | Course-specific wording | We removed course-specific wording. We explain the timing of the directional choice in our response to R3 M1 and distinguish the two-sided tests from exploratory upper tails. | I-B, II-C, III-A | Done |
| R2 m2 | Fractional ticks | We removed the participant index entirely. | Fig. 4 | Done |
| R2 m3 | Artifact link and versions | The paper links directly to the public repository under the authors’ names. The methods identify Python 3.12.10, NumPy 2.1.3 and SciPy 1.14.1. The run log includes the input checksum. No anonymous mirror is required to access these files. | II-D, [dependencies](requirements.txt), [log](results/run.txt) | Done |
| R2 m4 | Language and article digits | We removed language metadata and set article formatting to preserve ungrouped identifiers and page ranges. We checked unbroken article numbers, ranges and the absence of language tags in the PDF. | Page 4, [bibliography](paper/references.bib) | Done |

## Reviewer 3

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R3 M1 | Timing of hypotheses and family error | The original questions were two-sided. We chose a directional analysis after inspecting the earlier observations. We make no preregistration claim. For this study we report two-sided results and label directional results exploratory. Using 5% separately for each test could inflate the chance of at least one false positive. Holm controls that risk across RQ2 and RQ3. | II-C, III-A, Table II | Done |
| R3 M2 | Field replication details | The MAP group studied the route for up to three minutes and walked without phone guidance. The TBT group followed 2GIS during the walk. Each correct decision or classification earned one point. We describe recruitment and assignment, but cannot supply verbatim app prompts, intervention logs or individual exposure times. | II-A–B, Fig. 1, [protocol](docs/methodology_card.md) | Partial |
| R3 M3 | Independent verification and access | Anyone can regenerate the published estimates from the group distributions, including the distribution of paired habit differences. We validated the public input against a private export. A fresh run required neither workbook. Independent rescoring of the original responses still requires authorized access to both workbooks. | II-D, [input](data/processed/frequencies.csv), [checks](docs/stage3_handoff.md) | Done |
| R3 M4 | Stability and sample precision | The 95% percentile intervals span 3.43–23.43 pp for direction recall and 5.00–19.00 pp for recognition. Removing one participant at a time gave ranges of 10.98–14.55 pp and 10.79–13.01 pp, respectively. We also report BCa intervals. Conclusions concern near-immediate memory on one route. | III-B–C, IV-A–B, [stability checks](results/comparisons.csv) | Done |
| R3 m1 | Meaning of habit markers | We define a dot as one paired difference and identify the orange mean and interval. | Fig. 4 caption | Done |
| R3 m2 | DOI spacing and wrapping | We keep bare DOI values under one IEEE bibliography style. All 13 DOI links were checked in the typeset paper. Each DOI stays together on one line. | Page 4, [source](paper/main.tex) | Done |
