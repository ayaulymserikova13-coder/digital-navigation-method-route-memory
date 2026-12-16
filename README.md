# Digital Navigation Method and Route Memory in Young Adults

**Ayaulym Serikova and Gulnar Khabibullayeva · Narxoz University**

[Four-page IEEE paper](paper/main.pdf) · [Run log](results/run.txt) · [Notebook](notebooks/01_data_analysis.ipynb) · [Response to reviewers](Response_Letter.md) · [Verification record](docs/stage3_handoff.md)

Fifty new volunteers aged 18–21 walked one unfamiliar route in Almaty. A randomly shuffled list assigned 25 to a 2GIS map preview of up to three minutes followed by an independent walk (MAP) and 25 to turn-by-turn guidance while walking (TBT, the active baseline). After a two-minute rest, participants took an unexpected memory test. The earlier pilot used a different instrument and a separate sample.

## Reproduce the paper

Start in the repository root. Use **64-bit CPython 3.12.10** for the recorded environment. The first install needs network access. The calculations run offline on CPU. No Excel files, account, model weights, TeX installation or previous results are required. The runner reads one [public CSV](data/processed/frequencies.csv) and [configuration](configs/config.yaml). It creates the output directories and replaces the revised tables and figures.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe run_analysis.py
.\.venv\Scripts\python.exe -m unittest -v
.\.venv\Scripts\python.exe verify_paper.py
```

### Linux

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python run_analysis.py
python -m unittest -v
python verify_paper.py
```

The single command `python run_analysis.py` regenerates [comparisons](results/comparisons.csv), [descriptives](results/descriptives.csv), [recognition](results/recognition.csv), [habits](results/habits.csv), [sensitivity](results/sensitivity.csv), [run.txt](results/run.txt), five [plots](reports/figures) in PNG and PDF, and three [paper figure copies](paper/figures). It does not compile the article. See the [pdfLaTeX and Biber instructions](paper/README_START_HERE.txt). Run `verify_paper.py` after the analysis to check the current manuscript inputs against those tables, versions, citation keys and graphics.

### Docker on Linux or Windows with Linux containers

```sh
docker build -t p460:final .
docker run --rm --network none p460:final
docker run --rm --network none p460:final sh -ec "python -m unittest -v && python run_analysis.py && python verify_paper.py"
```

The image includes the CSV and sources. It excludes the private workbooks, pilot data, notebooks, precomputed results and graphics. To keep files on the host, run the following from a directory where the container name and destination are unused.

```sh
docker run --name p460-export --network none p460:final
docker cp p460-export:/app/results ./reproduced-results
docker cp p460-export:/app/reports ./reproduced-reports
docker rm p460-export
```

### Notebook

With the environment active, run `python -m jupyter lab` and select its Python kernel, or execute the notebook into a separate folder. On Windows use `.\.venv\Scripts\Activate.ps1` first, or call `.\.venv\Scripts\jupyter-nbconvert.exe` in place of `python -m jupyter nbconvert`.

```sh
python -m jupyter nbconvert --to notebook --execute notebooks/01_data_analysis.ipynb --output executed.ipynb --output-dir build --ExecutePreprocessor.kernel_name=python3 --ExecutePreprocessor.timeout=180
```

## Results to check

| Primary outcome | MAP mean (SD) | TBT mean (SD) | MAP − TBT, pp [95% CI] | Hedges’ g [95% CI] | Exact p | Holm p |
|---|---:|---:|---:|---:|---:|---:|
| RQ2 · Direction recall | 79.43% (12.43) | 66.29% (22.16) | +13.14 [3.43, 23.43] | 0.72 [0.21, 1.27] | 0.01605 | 0.01605 |
| RQ3 · Landmark recognition | 82.67% (10.18) | 70.67% (14.85) | +12.00 [5.00, 19.00] | 0.93 [0.41, 1.58] | 0.00236 | 0.00472 |

SDs and mean accuracy differences use percentage points (pp). Exact two-sided tests count equally likely 25/25 assignments, retaining ties and including the observed boundary. Holm covers these two outcomes. One-sided probabilities are exploratory. Marginal 95% percentile intervals use 10,000 participant resamples, seed 42. The log documents ordering, generator and versions. BCa and single-deletion checks are in the CSVs.

**RQ1 is descriptive.** In the previous 30 days, participants reported 15.78 TBT trips and 10.98 map-study trips on average. The paired **TBT − MAP** mean was +4.80 trips [3.38, 6.20]. Habit reports cannot explain the experimental effects. The study compares complete navigation procedures on one route and measures short-term memory.

## Data and access

- [Study protocol and bilingual questionnaire](docs/methodology_card.md) · [Quality checks and schema](docs/data_quality.md) · [Data flow](docs/domain_model.md) · [Prior studies](docs/literature.md)
- [Public analysis revision ca28740](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/tree/ca287405df9b42718c032db4cff191fd87aa3b78) supplies the analysis and data used here. Its compiled PDF was the pilot. For this checkout record `git rev-parse HEAD`.
- SHA-256 of `data/processed/frequencies.csv` (UTF-8, LF) is `a7a1012185bd11d608ca8c8c9a730d842e030332132cb6ab62b2deb6528ae00d`. Verify with `Get-FileHash data/processed/frequencies.csv -Algorithm SHA256` or `sha256sum data/processed/frequencies.csv`.
- `python src/process_data.py` validates the public input. Each metric has its own sorted distribution. Never link columns by rank. Use the original within-person `habit_delta` distribution for RQ1.
- Eligibility checks and item scoring require **both** the private response workbook and the answer key. There is no public download. Authorized holders can run the following in a **disposable checkout** with the two external paths substituted. This overwrites only the public frequency table. Compare its digest before running the analysis.

```sh
python src/process_data.py --responses "../private/ответы.xlsx" --key "../private/answer_key.xlsx"
```

## Historical and synthetic files

The 20-person pilot used five decisions and ten photographs. Its four summary CSVs in `data/processed/` (everything except `frequencies.csv`), `src/pilot_process_data.py` and `paper/verify_one_sided_tests.py` are historical. The [pilot revision](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/tree/7e1e42c) preserves its paper, plots and original instructions. Do not pool the cohorts. The optional `python src/benchmark.py` uses six synthetic records from [sample_results.csv](data/sample/sample_results.csv) and writes a separate ignored file.

[MIT license](LICENSE)
