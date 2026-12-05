
from pathlib import Path
import pandas as pd
import psycopg
import os
from dotenv import load_dotenv

# 1. Locate project and CSV
project_root = Path(__file__).resolve().parents[3]
csv_path = project_root / "data/raw/olist/olist_sellers_dataset.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"CSV not found: {csv_path}")

# 2. Load environment variables
load_dotenv(project_root / ".env", override=True)

db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise ValueError("POSTGRES_PASSWORD is missing")

# 3. Read CSV with correct data types
df = pd.read_csv(
    csv_path,
    dtype={
        "seller_id": str,
        "seller_zip_code_prefix": str,
        "seller_city": str,
        "seller_state": str
    }
)

# 4. Connect to PostgreSQL
connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="retailx",
    user="retailx",
    password=db_password
)

# 5. Insert seller records
try:
    with connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO sellers (
                    seller_id,
                    seller_zip_code_prefix,
                    seller_city,
                    seller_state
                )
                VALUES (%s, %s, %s, %s)
                """,
                df.astype(object).where(
                    pd.notna(df), None
                ).itertuples(index=False, name=None)
            )

    print(f"Successfully loaded {len(df)} seller records.")

finally:
    connection.close()

