
import pandas as pd
import pytest


# Sample product data for testing
@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "id": [1, 2, 3],
        "title": ["Laptop", "Phone", "Watch"],
        "price": [50000, 20000, 5000],
        "category": ["electronics", "electronics", "accessories"]
    })


# Test 1: Check missing values
def test_missing_values(sample_data):
    assert not sample_data[
        ["id", "title", "price", "category"]
    ].isnull().any().any()


# Test 2: Check duplicate IDs
def test_duplicate_ids(sample_data):
    assert not sample_data["id"].duplicated().any()


# Test 3: Check negative prices
def test_negative_prices(sample_data):
    assert (sample_data["price"] >= 0).all()


# Test 4: Check valid product IDs
def test_valid_ids(sample_data):
    assert (sample_data["id"] > 0).all()


# Test 5: Check price data type
def test_price_datatype(sample_data):
    assert pd.api.types.is_numeric_dtype(
        sample_data["price"]
    )


# Test 6: Check product count
def test_product_count(sample_data):
    assert len(sample_data) == 3
