# Week 1 — Explore a Dataset (Titanic EDA)

A beginner-friendly exploratory data analysis project using **Python, pandas, Matplotlib and Seaborn**.

## What this project does
- Downloads the public Titanic sample dataset (891 passenger records) from the Seaborn data repository.
- Displays the first rows, dataset shape, column data types, missing-value counts and descriptive statistics.
- Creates four visualizations: age histogram, survival count plot, survival rate by passenger class, and numeric correlation heatmap.
- Saves generated charts in `outputs/`.

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   python main.py
   ```
The first run needs an internet connection to download `data/titanic.csv`. The CSV is saved locally, so later runs can work without downloading it again.

## Google Colab
Upload `notebooks/week1_explore_titanic.ipynb` to Google Colab, then run **Runtime → Run all**. The notebook downloads the same public CSV and performs the analysis.

## Dataset
Seaborn example dataset: https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv

## Article used for the ML explanation
IBM — What is machine learning? https://www.ibm.com/think/topics/machine-learning

## Repository structure
- `main.py` — complete runnable analysis
- `notebooks/week1_explore_titanic.ipynb` — Google Colab notebook
- `requirements.txt` — Python dependencies
- `data/` — downloaded dataset is stored here after first run
- `outputs/` — generated charts
- `REPORT.docx` — assignment report
- `SUBMISSION_DESCRIPTION.txt` — 200+ word submission description

## Note
The report contains illustrative summary charts based on the standard 891-row Titanic sample. Run the notebook or `main.py` to generate the full dataset-driven visualizations directly from the CSV.
