
from pathlib import Path
import pandas as pd
import psycopg
import os
from dotenv import load_dotenv

# 1. Locate project and CSV
project_root = Path(__file__).resolve().parents[3]
csv_path = project_root / "data/raw/olist/olist_products_dataset.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"CSV not found: {csv_path}")

# 2. Load environment variables
load_dotenv(project_root / ".env", override=True)

db_password = os.getenv("POSTGRES_PASSWORD")

if not db_password:
    raise ValueError("POSTGRES_PASSWORD is missing")

df = pd.read_csv(csv_path)

# Rename source columns
df = df.rename(columns={
    "product_name_lenght": "product_name_length",
    "product_description_lenght": "product_description_length"
})

# Convert integer columns while preserving missing values
integer_columns = [
    "product_name_length",
    "product_description_length",
    "product_photos_qty"
]

for column in integer_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce").astype("Int64")

# 5. Connect to PostgreSQL
connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="retailx",
    user="retailx",
    password=db_password
)

# 6. Insert product records
try:
    with connection:
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO products (
                    product_id,
                    product_category_name,
                    product_name_length,
                    product_description_length,
                    product_photos_qty,
                    product_weight_g,
                    product_length_cm,
                    product_height_cm,
                    product_width_cm
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                df.astype(object).where(
                    pd.notna(df), None
                ).itertuples(index=False, name=None)
            )

    print(f"Successfully loaded {len(df)} product records.")

finally:
    connection.close()