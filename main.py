"""
Week 1: Explore a Dataset — Titanic EDA
Run: python main.py
The script downloads the public Titanic CSV if it is not already present.
"""
from pathlib import Path
import urllib.request
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
DATA_DIR.mkdir(exist_ok=True)
OUT_DIR.mkdir(exist_ok=True)
CSV_PATH = DATA_DIR / "titanic.csv"
DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"

def load_data():
    if not CSV_PATH.exists():
        print("Downloading Titanic dataset...")
        urllib.request.urlretrieve(DATA_URL, CSV_PATH)
    return pd.read_csv(CSV_PATH)

def main():
    df = load_data()
    print("\\nFIRST FIVE ROWS\\n", df.head())
    print("\\nDATASET SHAPE:", df.shape)
    print("\\nCOLUMN TYPES\\n", df.dtypes)
    print("\\nMISSING VALUES\\n", df.isnull().sum())
    print("\\nBASIC STATISTICS\\n", df.describe(include="all").T)

    # Chart 1: age distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(df["age"].dropna(), bins=25, kde=True)
    plt.title("Distribution of Passenger Ages")
    plt.xlabel("Age")
    plt.ylabel("Passenger count")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "age_histogram.png", dpi=160)
    plt.close()

    # Chart 2: survival count
    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="alive", order=["no", "yes"])
    plt.title("Titanic Passenger Survival")
    plt.xlabel("Survived")
    plt.ylabel("Passenger count")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "survival_count.png", dpi=160)
    plt.close()

    # Chart 3: survival rate by passenger class
    plt.figure(figsize=(7, 5))
    sns.barplot(data=df, x="class", y="survived", order=["First", "Second", "Third"])
    plt.title("Survival Rate by Passenger Class")
    plt.xlabel("Passenger class")
    plt.ylabel("Survival rate")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "survival_by_class.png", dpi=160)
    plt.close()

    # Chart 4: numeric correlation heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(df.select_dtypes(include="number").corr(), annot=True,
                cmap="coolwarm", fmt=".2f", linewidths=.5)
    plt.title("Correlation Heatmap of Numeric Features")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "correlation_heatmap.png", dpi=160)
    plt.close()

    print("\\nCharts saved in the outputs folder.")
    print("Analysis completed successfully.")

if __name__ == "__main__":
    main()
