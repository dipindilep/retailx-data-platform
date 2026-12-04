
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw/olist")

for file in sorted(DATA_DIR.glob("*.csv")):
    df = pd.read_csv(file)

    print("-" * 55)
    print(f"Dataset: {file.name}")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
