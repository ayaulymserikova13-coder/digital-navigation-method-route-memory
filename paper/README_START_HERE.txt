Digital Navigation Method and Route Memory in Young Adults
Ayaulym Serikova and Gulnar Khabibullayeva

The current main.pdf covers the new 50-person cohort. The earlier 20-person
paper is preserved in Git at 7e1e42c. The old verify_one_sided_tests.py
requires a private pilot workbook and plays no role in this analysis.

From the repository root, install the dependencies as described in README.md.
Run these commands with Python 3.12.10 and a TeX distribution that includes
IEEEtran, biblatex-ieee, pdfLaTeX, Biber and the standard fonts.

python run_analysis.py
python verify_paper.py
cd paper
pdflatex -halt-on-error main.tex
biber main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex

Check the final main.log and main.blg. The four pages include both tables,
four figures and all 13 references. The figure PDFs are generated from the
public frequencies. The title, author names and bibliography are in main.tex
and references.bib. The source sections are in sections/.

For Overleaf, use main.tex as the root file with references.bib, sections/
and figures/ alongside it. Select pdfLaTeX and Biber. Neither workbook is
needed for the manuscript or the public analysis.
