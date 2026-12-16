# Verification record for the revised cohort

This record follows the [stage 2 handoff](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/blob/ca287405df9b42718c032db4cff191fd87aa3b78/docs/stage3_handoff.md). PR #3 introduced the counts and protocol. PR #4 integrated the revised analysis. Both tips are ancestors of [ca28740](https://github.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/tree/ca287405df9b42718c032db4cff191fd87aa3b78). The public analysis and frequency table are unchanged here.

## Independent checks

1. Re-exported counts in a disposable directory from the two authorized workbooks and independently recounted each bin using the English key. All 19 bilingual codes and unit weights agreed. Both source files were unchanged. The resulting 133 bins matched the public CSV byte for byte. An unauthenticated download of [the input at ca28740](https://raw.githubusercontent.com/ayaulymserikova13-coder/digital-navigation-method-route-memory/ca287405df9b42718c032db4cff191fd87aa3b78/data/processed/frequencies.csv) had the same [SHA-256](data_quality.md).
2. Tested 64-bit CPython 3.12.10 on Windows in a new environment and a new clone on a second drive, including a space and Cyrillic characters in the path. Excluded result CSVs, all figures, the compiled article, private data, synthetic sample and pilot outputs. Cleared notebook outputs before execution. The new kernel produced all three notebook plots. The command-line runner also worked from outside the clone.
3. Built the Linux amd64 image from the official Python slim Bookworm base and ran the analysis without network access. The only input under `data/` was the public CSV. Unit tests use generated fixtures for importer failures. The Docker build and Python package installation require internet access.
4. Compared all five regenerated tables with the public ones, using relative tolerance 1e−10 and absolute tolerance 1e−11 for floating-point values. The Windows PNGs matched byte for byte. All five PDF plots had identical labels and pixels at 300 dpi. Rendered output can agree even when PDF bytes or font metadata differ.
5. Recomputed the exact tails independently by grouping equal scores and weighting the choices of k from a bin of size m by the binomial coefficient. Both outcomes had 126,410,606,437,752 balanced assignments. The inclusive MAP-greater tails contained 1,014,413,052,764 and 149,211,240,289 assignments respectively. Complementary assignments give equal lower tails. The two-sided probabilities and Holm results agreed with [comparisons.csv](../results/comparisons.csv).
6. Independently checked sample moments, quartiles, ceiling counts, pooled SD and gamma correction, resampling with the [logged order](../results/run.txt), BCa bias and jackknife acceleration, all single deletions and the power at each approximate detection threshold. These checks used the separate distributions. Individual-level associations cannot be recovered.
7. Compiled [main.tex](../paper/main.tex) using pdfLaTeX, Biber 2.18 and two further pdfLaTeX passes. Inspected the four two-column pages, two tables, four figures, equation links and 13 DOI links. The final TeX log contained no missing citations, undefined references or overfull boxes.

## How to audit a claim

Run the [README commands](../README.md) before `python verify_paper.py`. The verifier checks the actual input sections and table cells in their displayed order. It also checks the context of numerical claims in the abstract, results and planning paragraph. It intentionally fails when the wording or units change. Review any such change against the following sources.

| Location | Data and transformation |
|---|---|
| Abstract, II-A and Fig. 1 | [Protocol](methodology_card.md) and [configuration](../configs/config.yaml) for design settings. Ages and group sizes come from the observed distributions. Field conduct relies on author records. |
| Table I | [Descriptives](../results/descriptives.csv) by assigned group and field, sample mean and SD of age, experience and both trip counts |
| Eqs. (1)–(2), Table II, Figs. 2–3 | [Counts](../data/processed/frequencies.csv) and [comparisons](../results/comparisons.csv), direction then landmark, MAP minus TBT. Divide the excess correct totals by 25 for 0.92 decisions and 1.44 classifications per person. Report percentages for arm means and pp for differences. Round probabilities from CSV precision. |
| III-A | [Recognition](../results/recognition.csv) by group. Hits use 150 targets and false alarms use 150 foils per arm. The gain of 36 comprises 29 additional hits and 7 additional correct rejections. |
| III-B, IV-B | [Sensitivity](../results/sensitivity.csv) and the first equal-arm size reaching 80% power under the two-sided pooled t approximation at 0.025. Planning estimates of 37 and 23 use observed Cohen’s d. They are provisional. |
| III-C, Fig. 4 | Pooled trip medians and quartiles in descriptives. [Habits](../results/habits.csv) uses original within-person TBT minus MAP trips, including sign counts, marginal intervals and deletion range. |
| I, III-D | [Source comparisons](literature.md). The driving contrast converts error to accuracy by subtraction. Omnibus effects and discriminability have different units. |

## Post-merge checks and field clarifications

The Windows rerun reproduced the five published CSV tables after normalization of line endings. All 21 tests passed. The authors clarified the task order, the common photograph sequence, the selection criteria, the two-minute standing interval and the absence of navigation hints. See the [protocol](methodology_card.md) and the [35 responses](../Response_Letter.md). The instructor’s guidance about committee review is recorded separately from any formal institutional determination. These clarifications do not change the input or the statistical estimates.
