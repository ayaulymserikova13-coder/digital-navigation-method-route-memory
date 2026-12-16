FROM python:3.12.10-slim-bookworm

WORKDIR /app
ENV MPLBACKEND=Agg PYTHONUTF8=1
COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt && python -m pip check

COPY configs/config.yaml configs/
COPY data/processed/frequencies.csv data/processed/
COPY src/analysis.py src/process_data.py src/visualize.py src/
COPY docs/data_quality.md docs/
COPY paper/main.tex paper/references.bib paper/
COPY paper/sections/*.tex paper/sections/
COPY run_analysis.py verify_paper.py test_*.py ./

CMD ["python", "run_analysis.py"]
