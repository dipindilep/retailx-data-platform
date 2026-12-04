from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/raw/olist")

for file in sorted(DATA_DIR.glob("*.csv")):
    df = pd.read_csv(file, nrows=5)

    print("\n" + "=" * 60)
    print(f"FILE: {file.name}")
    print("=" * 60)

    print("COLUMNS:")
    print(df.columns.tolist())

    print("\nSAMPLE DATA:")
    print(df.head(3).to_string(index=False))
