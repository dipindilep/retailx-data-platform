
from pathlib import Path
import pandas as pd
import psycopg
import os
from dotenv import load_dotenv

# 1. Locate project and CSV
project_root = Path(__file__).resolve().parents[3]
csv_path = project_root / "data/raw/olist/olist_customers_dataset.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"CSV file not found: {csv_path}")

# 2. Load environment variables
load_dotenv(project_root / ".env", override=True)

db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise ValueError("POSTGRES_PASSWORD is missing from .env")

# 3. Read CSV
df = pd.read_csv(
    csv_path,
    dtype={
        "customer_id": str,
        "customer_unique_id": str,
        "customer_zip_code_prefix": str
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

try:
    with connection:
        with connection.cursor() as cursor:

            # Avoid duplicate insertion
    
            cursor.executemany(
                """
                INSERT INTO customers (
                    customer_id,
                    customer_unique_id,
                    customer_zip_code_prefix,
                    customer_city,
                    customer_state
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                df.itertuples(index=False, name=None)
            )

    print(f"Successfully loaded {len(df)} customer records.")

finally:
    connection.close()
