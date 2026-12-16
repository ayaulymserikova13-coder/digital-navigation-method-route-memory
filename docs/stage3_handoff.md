# Stage 3 handoff to Gulnar

## Reproduce the submitted numbers

Base for stage 2 is PR #3 at 34b946f. Keep the consent statement and the original paired differences. Do not rescore or publish workbooks as part of public reproduction. The older data/processed CSV summaries, paper/verify_one_sided_tests.py and paper/main.pdf are pilot artifacts. Only frequencies.csv supplies the revised estimates.

Use Python 3.12.10 for the closest match. With a fresh virtual environment activated, run from the repository root

```sh
python -m pip install -r requirements.txt
python src/process_data.py
python -m unittest -v
python run_analysis.py
python verify_paper.py
python -m jupyter nbconvert --to notebook --execute notebooks/01_data_analysis.ipynb --output executed.ipynb --output-dir build --ExecutePreprocessor.timeout=180
```

Create build/ before the notebook command or use Restart Kernel and Run All. Select a kernel using the same interpreter. Local notebook execution used nbclient with Jupyter 1.1.1, nbconvert 7.17.2 and ipykernel 6.29.5 installed. Match results/run.txt for analysis versions, SHA-256, seed and order. Other supported versions should be checked numerically before release. Record a tested environment in the final README.

- Compare results/comparisons.csv, descriptives.csv, recognition.csv, habits.csv and sensitivity.csv to Tables I–II, the abstract and discussion. Check exact p rounding from CSV. The log display rounds to six decimals.
- The leave-one-out bounds are ranges of estimates. The two t-model planning sizes printed by verify_paper.py are illustrative. Do not claim prospective power or simultaneous confidence intervals.
- Check reports/figures/ against paper/figures/ and the notebook. Rendered scores, group_differences and navigation_habits should follow the protocol diagram.
- Ensure the final Docker context includes the public CSV, configs, analysis and plotting modules, runner and dependencies. Exclude private data. Test the default workflow and notebook in a clean clone. The old benchmark is separate.
- Compile the IEEE source with Biber. Verify exactly four two-column pages including references, figure order, readable text, equation links, table widths, article identifiers without spaces, page ranges and DOI wraps. Check the citation to Ben-Elia Table 1. Replace the pilot PDF only after these checks. Do not reduce standard IEEE font sizes to fit.
- Update the README stage label and links, archive pilot instructions clearly, link the verified release revision and log, and update [the response matrix](../Response_Letter.md) only after actual checks. Confirm whether the submission needs an anonymous artifact link.
- Ask the authors about any prior Task 5 commitments, institutional records, intervention logs, gender, allocation concealment, test and photo order, photo selection, scoring blinding, guidance wording, mixed-method trips and experience anchors. Walking duration was unmeasured. The exact Russian questions are in methodology_card.md. No additional oversight claim is supported. See literature.md for missing source detail.
- Prepare 3–5 slides for five minutes across both speakers, then three minutes of questions. Cover the gap, active comparison, tied scores and adjusted results, limitations and next experiment. Be ready to explain the sign reversal for RQ1 and the independent cohort.
- After the final PR, Ayaulym should independently check all numbers and conclusions against the released CSVs.

## Proposed stage 2 PR

**Title** Report exact two-sided route-memory analyses and respond to all three reviews

**Body** This branch uses the merged public frequencies for the independent 50-person study. It adds exact balanced tests, Holm correction, participant bootstrap intervals, sensitivity checks, figures, an executed notebook and revised manuscript sources. The response matrix tracks 35 items. The final PDF, release documentation, Docker and clean-clone validation remain with stage 3. No private input is needed for the public analysis.
