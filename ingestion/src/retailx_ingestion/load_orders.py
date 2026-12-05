
from pathlib import Path
import pandas as pd
import psycopg
import os
from dotenv import load_dotenv

# 1. Locate project and CSV
project_root = Path(__file__).resolve().parents[3]
csv_path = project_root / "data/raw/olist/olist_orders_dataset.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"CSV not found: {csv_path}")

# 2. Load environment variables
load_dotenv(project_root / ".env", override=True)

db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise ValueError("POSTGRES_PASSWORD is missing")

# 3. Read CSV
df = pd.read_csv(csv_path)

# 4. Convert timestamp columns
timestamp_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in timestamp_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

# 5. Connect to PostgreSQL
connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="retailx",
    user="retailx",
    password=db_password
)

# 6. Insert order records
try:
    with connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO orders (
                    order_id,
                    customer_id,
                    order_status,
                    order_purchase_timestamp,
                    order_approved_at,
                    order_delivered_carrier_date,
                    order_delivered_customer_date,
                    order_estimated_delivery_date
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                df.astype(object).where(
                    pd.notna(df), None
                ).itertuples(index=False, name=None)
            )

    print(f"Successfully loaded {len(df)} order records.")

finally:
    connection.close()
