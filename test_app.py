import pandas as pd
import pytest

from app import load_data


def test_dataset_loads():
    data = load_data()
    assert not data.empty


def test_required_columns_exist():
    data = load_data()

    required_columns = [
        "Date", "Product", "Category",
        "Region", "Units_Sold", "Unit_Price"
    ]

    for column in required_columns:
        assert column in data.columns


def test_dataset_has_30_records():
    data = load_data()
    assert len(data) == 30


def test_revenue_calculation():
    data = load_data()

    expected_revenue = (
        data["Units_Sold"] * data["Unit_Price"]
    )

    assert (data["Revenue"] == expected_revenue).all()


def test_no_missing_values():
    data = load_data()
    assert not data.isnull().any().any()


def test_sales_values_are_non_negative():
    data = load_data()

    assert (data["Units_Sold"] >= 0).all()
    assert (data["Unit_Price"] >= 0).all()