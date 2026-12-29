
import requests
import json
import os


def extract_products():

    # API endpoint
    url = "https://fakestoreapi.com/products"

    try:
        # Send GET request to API
        response = requests.get(url, timeout=30)

        # Check whether request was successful
        response.raise_for_status()

        # Convert JSON response into Python data
        products = response.json()

        # Get project root directory
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        # Create data directory path
        data_folder = os.path.join(project_root, "data")

        # Create folder if it doesn't exist
        os.makedirs(data_folder, exist_ok=True)

        # Define JSON output path
        file_path = os.path.join(data_folder, "products.json")

        # Save extracted data
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(products, file, indent=4)

        print(f"Successfully extracted {len(products)} products!")
        print(f"Data saved at: {file_path}")

        return products

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


if __name__ == "__main__":
    extract_products()
