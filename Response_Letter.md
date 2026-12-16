# P460 · Response to the three reviewers

Thank you for identifying where the pilot evidence was too weak for the claims. The revision reports an independent field study of 50 new participants with seven direction decisions and twelve photographs. No pilot observations enter these estimates. Changes from the pilot cannot be assigned to sample size alone. We retained the active comparator, separate memory outcomes and descriptive treatment of habits.

This letter addresses the original reports in order. No previously submitted Task 5 letter was available for comparison. **Done** refers to the revised sources and local analyses. **Partial** identifies missing evidence or a pending release check. Unavailable details are identified in the corresponding response. The existing compiled paper still represents the pilot.

## Reviewer 1

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R1 M1 | Direction chosen after seeing data | We disclose the pilot revision and use balanced exact two-sided tests. Upper tails are exploratory. We report the new cohort separately without claiming to have retested the original pilot. | Abstract, II Statistical Analysis, III Experimental Outcomes, IV | Done |
| R1 M2 | Two unadjusted primary outcomes | We applied Holm to RQ2 and RQ3 only. The adjusted probabilities are 0.01605 and 0.00472. | II Statistical Analysis, Table II | Done |
| R1 M3 | Power, standardized effects and replication | The pilot direction finding was inconclusive. We report corrected g and intervals for both new estimates, detectable effects at two thresholds and provisional replication sizes. | Table II, III Precision and Sensitivity, IV, verify_paper.py | Done |
| R1 M4 | Resolution, guessing, bias and materials | We give response formats, chance levels, target and foil counts, hits, false alarms, score steps, perfect scores and distributions. Photo selection and order remain unverified. | II Measures, III Experimental Outcomes, Fig. 2 | Partial |
| R1 M5 | Participants, assignment, consent, oversight and exposure | We report age, recruitment, voluntary consent, shuffled allocation, seven decisions, unexpected test and rest. Walking times were never recorded. Gender, concealment, blinding and order are unavailable. Institutional review needs separate author verification. | II Design, Table I, Fig. 1, IV | Partial |
| R1 M6 | Interval coverage and reproducibility | We added BCa checks, public marginal counts, software versions, SHA-256 and a one-command analysis. We removed the benchmark from the paper. Linked records remain private. Release revision and Docker verification are pending. | II Data Handling, III Precision, results/run.txt | Partial |
| R1 M7 | Habit distribution and comparison with field studies | We added arm summaries, pooled quartiles, influence checks and the original Russian questions. We compare driver error rates and explain why pedestrian stops cannot supply a matching accuracy estimate. | Table I, III Habits and Interpretation, docs/methodology_card.md, docs/literature.md | Done |
| R1 m1 | Inconsistent units | We define percentage points (pp) for differences and use percentages for accuracy. | II Measures, Table II | Done |
| R1 m2 | Inconsistent p precision | We report experimental probabilities to five decimal places. | III Experimental Outcomes, Table II | Done |
| R1 m3 | Equation citation style | We use numbered equation references together in IEEE form. | II Statistical Analysis | Done |
| R1 m4 | Instructional tone | We describe resampling by arm and resampling of paired differences in the past tense. | II Statistical Analysis | Done |
| R1 m5 | Incomplete results table | We include arm sizes, SDs, standardized effects and intervals in the outcome columns. | Table II | Done |
| R1 m6 | Contrast title and zero meaning | We removed the duplicate title and used a minus sign. The caption defines zero as equality of means. | Fig. 3 | Done |
| R1 m7 | Fractional index and unexplained marker | We ordered within-person differences, omitted indices and defined dots, diamond and interval. | Fig. 4 | Done |
| R1 m8 | Boxed workflow | The protocol now branches by assignment and rejoins at the test using arrows. | Fig. 1 | Done |
| R1 m9 | Missing protocol details in table | Table I now covers participants. The adjacent methods specify rest activity, exact inference, draws and software. | II Design, Statistical Analysis and Data Handling | Done |
| R1 m10 | Question order | We lead with RQ2 and RQ3 and retain the original identifiers for traceability. | I Research Questions | Done |
| R1 m11 | Language artifacts | We removed language fields from all affected records. | paper/references.bib | Done |
| R1 m12 | Dense abstract | We retained the two mean gaps and identified the pilot's post-data choice without listing all tests. | Abstract | Done |

## Reviewer 2

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R2 M1 | Asymmetric tests, multiplicity and sensitivity | We use two-sided primary tests and marginal two-sided intervals, explain their different targets and report Holm, exploratory upper tails and 80% detection thresholds for the revised design. | II Statistical Analysis, Table II, III Precision | Done |
| R2 M2 | Coarse scores and recognition bias | We show tied scores and ceilings and separate target and foil rates. We report empirical proportions, so no extreme-rate transformation was used. | Fig. 2, III Experimental Outcomes | Done |
| R2 M3 | Deliberate encoding | We document no advance warning and explain how preview could still encourage deliberate study. Attention was unmeasured. | II Design, IV Threats | Done |
| R2 M4 | Allocation, ethics, demographics and route | We give assignment mechanism, voluntary consent, age, route length and setting, decision count and observed absence of deviations. Gender and interventions remain unconfirmed. Authors must check institutional records separately. | Table I, II Design and Measures | Partial |
| R2 M5 | Group habits and score spread | We present means and sample SDs by arm as context, and separate score distributions with mean marks. We draw no inference of baseline imbalance. | Table I, Fig. 2, III Habits | Done |
| R2 M6 | Compare sample, delay and effect across settings | We added sample sizes and contrasted six-route walking, real driving and virtual tasks. We give driver error and virtual effect measures. Exact delays and comparable effects are unavailable for some tasks. | I Prior Work, III Interpretation, docs/literature.md | Partial |
| R2 m1 | Course-specific wording | We removed the course approval language and disclosed the timing of the pilot change. | Abstract, I, II Statistical Analysis | Done |
| R2 m2 | Fractional ticks | We removed the participant index entirely. | Fig. 4 | Done |
| R2 m3 | Artifact link and versions | Methods links the named project and gives analysis versions. The final public revision and any anonymous distribution requirement remain to be checked. | II Data Handling, results/run.txt | Partial |
| R2 m4 | Language and article digits | We removed language metadata and set article formatting to preserve ungrouped identifiers and page ranges. Final typeset inspection remains pending. | paper/main.tex, paper/references.bib | Partial |

## Reviewer 3

| ID | Concern | Author response and change | Location | Status |
|---|---|---|---|---|
| R3 M1 | Timing of hypotheses and family error | The pilot originally used two-sided wording. We identify its later directional choice in Methods and make no preregistration claim. We explain unadjusted risk and report both adjusted tests for the independent study. | Abstract, II Statistical Analysis, Table II | Done |
| R3 M2 | Field replication details | We give recruitment, route, 2GIS timing, allocation and key-based scoring. Verbatim prompts, interventions and individual exposure times are unavailable. | II Design and Measures, docs/data_quality.md | Partial |
| R3 M3 | Independent verification and access | We provide validated marginal frequencies including precomputed paired differences, a checksum and public commands. Only authorized workbook holders can rescore. Publication and clean-clone verification remain pending. | II Data Handling, docs/data_quality.md, results/run.txt | Partial |
| R3 M4 | Stability and sample precision | We report marginal and BCa intervals, deletion ranges per outcome and approximate design sensitivity. Conclusions are limited to this sample and procedure. | III Precision and Habits, IV | Done |
| R3 m1 | Meaning of habit markers | We define a dot as one paired difference and identify the orange mean and interval. | Fig. 4 caption | Done |
| R3 m2 | DOI spacing and wrapping | We keep bare DOI values under one IEEE bibliography style. Final line breaks and spacing require visual inspection of the new PDF. | paper/references.bib, paper/main.tex | Partial |
