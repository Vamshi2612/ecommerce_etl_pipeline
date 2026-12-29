
import pandas as pd
import json
import os


def transform_products():

    # Get project root directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Locate extracted JSON file
    input_file = os.path.join(project_root, "data", "products.json")

    # Read JSON data
    with open(input_file, "r", encoding="utf-8") as file:
        products = json.load(file)

    # Convert JSON records into DataFrame
    df = pd.DataFrame(products)

    print("Original records:", len(df))

    # Remove duplicate records
    df.drop_duplicates(subset=["id"], inplace=True)

    # Remove records with missing important values
    df.dropna(subset=["id", "title", "price", "category"], inplace=True)

    # Convert price into numeric format
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Remove invalid or negative prices
    df.dropna(subset=["price"], inplace=True)
    df = df[df["price"] >= 0]

    # Standardize text columns
    df["title"] = df["title"].str.strip()
    df["category"] = df["category"].str.strip().str.lower()

    # Extract rating information
    df["rating_rate"] = df["rating"].apply(
        lambda x: x.get("rate") if isinstance(x, dict) else None
    )

    df["rating_count"] = df["rating"].apply(
        lambda x: x.get("count") if isinstance(x, dict) else None
    )

    # Remove nested rating column
    df.drop(columns=["rating"], inplace=True)

    # Add extraction timestamp
    df["processed_at"] = pd.Timestamp.now()

    # Save transformed data
    output_file = os.path.join(project_root, "data", "transformed_products.csv")
    df.to_csv(output_file, index=False)

    print("Transformed records:", len(df))
    print("Transformation completed successfully!")
    print("Saved at:", output_file)

    return df


if __name__ == "__main__":
    transform_products()
