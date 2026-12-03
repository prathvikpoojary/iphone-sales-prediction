"""Tests for the iPhone Sales Analysis project."""

from pathlib import Path
import sys

import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.dashboard_data import load_dashboard_data
from src.data_cleaning import clean_data, load_dataset
from src.exploratory_analysis import basic_summary, product_analysis, sales_metrics


DATA_PATH = PROJECT_ROOT / "data" / "iphone_sales.csv"


def test_dataset_loading():
    data = load_dataset(DATA_PATH)
    assert not data.empty
    assert "Revenue" in data.columns


def test_dataset_cleaning():
    data = load_dataset(DATA_PATH)
    cleaned = clean_data(data)
    assert not cleaned.empty
    assert cleaned["Order_Date"].dtype.kind == "M"
    assert cleaned.isna().sum().sum() == 0


def test_missing_value_handling():
    data = pd.DataFrame({
        "Order_ID": ["A", "B"],
        "Order_Date": ["2024-01-01", "2024-01-02"],
        "iPhone_Model": ["iPhone 15", "iPhone 16"],
        "Storage_Variant": ["128GB", "256GB"],
        "Color": ["Black", "Blue"],
        "Price": [800.0, None],
        "Units_Sold": [2, 3],
        "Revenue": [1600.0, None],
        "Region": ["North", "South"],
        "City": ["Boston", "Dallas"],
        "Customer_Age": [30, None],
        "Customer_Gender": ["Female", "Male"],
    })
    cleaned = clean_data(data)
    assert cleaned.isna().sum().sum() == 0
    assert cleaned["Revenue"].tolist() == [1600.0, 800.0 * 3]


def test_revenue_calculation():
    data = pd.DataFrame({
        "Order_ID": ["A"],
        "Order_Date": ["2024-01-01"],
        "iPhone_Model": ["iPhone 15"],
        "Storage_Variant": ["128GB"],
        "Color": ["Black"],
        "Price": [799.0],
        "Units_Sold": [4],
        "Revenue": [1.0],
        "Region": ["East"],
        "City": ["Boston"],
        "Customer_Age": [25],
        "Customer_Gender": ["Other"],
    })
    cleaned = clean_data(data)
    assert cleaned.loc[0, "Revenue"] == 799.0 * 4


def test_units_and_basic_analysis():
    data = load_dataset(DATA_PATH)
    cleaned = clean_data(data)
    metrics = sales_metrics(cleaned)
    assert metrics["total_units_sold"] == int(cleaned["Units_Sold"].sum())
    assert metrics["total_revenue"] == float(cleaned["Revenue"].sum())
    summary = basic_summary(cleaned)
    assert summary["shape"][0] == len(cleaned)


def test_product_analysis():
    data = load_dataset(DATA_PATH)
    cleaned = clean_data(data)
    products = product_analysis(cleaned)
    assert products["best_selling_model"] in cleaned["iPhone_Model"].unique()
    assert products["highest_revenue_model"] in cleaned["iPhone_Model"].unique()


def test_dashboard_loads_uploaded_csv_content():
    data = pd.DataFrame({
        "Order_ID": ["UPLOAD-1"],
        "Order_Date": ["2025-01-01"],
        "iPhone_Model": ["iPhone 16"],
        "Storage_Variant": ["256GB"],
        "Color": ["Blue"],
        "Price": [899],
        "Units_Sold": [2],
        "Region": ["West"],
        "Customer_Age": [35],
    })

    cleaned = load_dashboard_data(data.to_csv(index=False).encode("utf-8"))

    assert len(cleaned) == 1
    assert cleaned.loc[0, "Revenue"] == 1798


def test_dashboard_rejects_csv_missing_required_columns():
    data = pd.DataFrame({"Order_Date": ["2025-01-01"]})

    with pytest.raises(ValueError, match="iPhone_Model"):
        load_dashboard_data(data.to_csv(index=False).encode("utf-8"))
