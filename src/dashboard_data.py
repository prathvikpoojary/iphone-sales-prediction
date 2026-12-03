"""Load and validate CSV data used by the interactive dashboard."""

from io import BytesIO

import pandas as pd

from src.data_cleaning import clean_data


REQUIRED_DASHBOARD_COLUMNS = {
    "Order_ID",
    "Order_Date",
    "iPhone_Model",
    "Storage_Variant",
    "Color",
    "Price",
    "Units_Sold",
    "Region",
    "Customer_Age",
}


def load_dashboard_data(csv_content: bytes) -> pd.DataFrame:
    """Parse, validate, and clean CSV content for dashboard use."""
    data = pd.read_csv(BytesIO(csv_content))
    missing_columns = sorted(REQUIRED_DASHBOARD_COLUMNS - set(data.columns))
    if missing_columns:
        raise ValueError(
            "CSV is missing required columns: " + ", ".join(missing_columns)
        )

    cleaned = clean_data(data)
    if cleaned.empty:
        raise ValueError("CSV contains no valid sales records after cleaning.")
    for column in ("Price", "Units_Sold", "Customer_Age"):
        if cleaned[column].isna().all():
            raise ValueError(f"CSV must contain at least one valid {column} value.")

    return cleaned
