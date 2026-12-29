
from src.extract import extract_products
from src.transform import transform_products
from src.load import load_products
from src.monitor import logging, send_failure_email

def run_pipeline():

    print("\n========== ETL PIPELINE STARTED ==========\n")

    try:
        # Step 1: Extract
        print("STEP 1: Extracting data...")
        products = extract_products()

        if products is None:
            raise Exception("Data extraction failed")

        # Step 2: Transform
        print("\nSTEP 2: Transforming data...")
        transformed_data = transform_products()

        if transformed_data is None or transformed_data.empty:
            raise Exception("Data transformation failed")

        # Step 3: Load
        print("\nSTEP 3: Loading data into PostgreSQL...")
        load_products()

        print("\n========== PIPELINE COMPLETED ==========")

    except Exception as error:
        logging.exception("ETL pipeline failed")
        send_failure_email(error)
        print("Pipeline failed:", error)


if __name__ == "__main__":
    run_pipeline()
