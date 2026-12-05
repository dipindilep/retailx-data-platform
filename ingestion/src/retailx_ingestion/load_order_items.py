
from pathlib import Path
import pandas as pd
import psycopg
import os
from dotenv import load_dotenv

# 1. Locate project and CSV
project_root = Path(__file__).resolve().parents[3]
csv_path = project_root / "data/raw/olist/olist_order_items_dataset.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"CSV not found: {csv_path}")

# 2. Load environment variables
load_dotenv(project_root / ".env", override=True)

db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise ValueError("POSTGRES_PASSWORD is missing")

# 3. Read CSV with appropriate data types
df = pd.read_csv(
    csv_path,
    dtype={
        "order_id": str,
        "product_id": str,
        "seller_id": str
    }
)

# 4. Convert timestamp column
df["shipping_limit_date"] = pd.to_datetime(
    df["shipping_limit_date"],
    errors="coerce"
)

# 5. Connect to PostgreSQL
connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="retailx",
    user="retailx",
    password=db_password
)

# 6. Insert order item records
try:
    with connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO order_items (
                    order_id,
                    order_item_id,
                    product_id,
                    seller_id,
                    shipping_limit_date,
                    price,
                    freight_value
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                df.astype(object).where(
                    pd.notna(df), None
                ).itertuples(index=False, name=None)
            )

    print(f"Successfully loaded {len(df)} order item records.")

finally:
    connection.close()
