
import pandas as pd
import os
import logging
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(project_root, ".env"))

# Configure logging
logging.basicConfig(
    filename=os.path.join(project_root, "etl_pipeline.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_products():

    csv_file = os.path.join(
        project_root, "data", "transformed_products.csv"
    )

    df = pd.read_csv(csv_file)
    df["processed_at"] = pd.to_datetime(df["processed_at"],errors="coerce")

    # Validate incoming data
    required_columns = ["id", "title", "price", "category"]

    if not all(col in df.columns for col in required_columns):
        raise ValueError("Required columns are missing")

    if df["id"].isnull().any():
        raise ValueError("Product IDs cannot be null")

    if df["id"].duplicated().any():
        raise ValueError("Duplicate product IDs found")

    if (df["price"] < 0).any():
        raise ValueError("Negative prices found")

    engine = create_engine(
        f"postgresql+psycopg2://{os.getenv('DB_USER')}:"
        f"{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:"
        f"{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )

    try:
        # Create table if it does not exist
        with engine.begin() as connection:
            connection.execute(text("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY,
                    title TEXT,
                    price NUMERIC,
                    description TEXT,
                    category TEXT,
                    image TEXT,
                    rating_rate NUMERIC,
                    rating_count INTEGER,
                    processed_at TIMESTAMP
                )
            """))

        # Incremental loading using UPSERT
        df.to_sql(
            "staging_products",
            engine,
            if_exists="replace",
            index=False
        )

        with engine.begin() as connection:
            connection.execute(text("""
                INSERT INTO products
                SELECT * FROM staging_products
                ON CONFLICT (id)
                DO UPDATE SET
                    title = EXCLUDED.title,
                    price = EXCLUDED.price,
                    description = EXCLUDED.description,
                    category = EXCLUDED.category,
                    image = EXCLUDED.image,
                    rating_rate = EXCLUDED.rating_rate,
                    rating_count = EXCLUDED.rating_count,
                    processed_at = EXCLUDED.processed_at
            """))

            connection.execute(text(
                "DROP TABLE staging_products"
            ))

        logging.info("Successfully loaded %s products", len(df))
        print(f"Successfully loaded {len(df)} products!")

    except Exception:
        logging.exception("Data loading failed")
        raise

    finally:
        engine.dispose()


if __name__ == "__main__":
    load_products()
