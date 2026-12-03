"""Load and clean iPhone sales data."""

from pathlib import Path

import pandas as pd


NUMERIC_COLUMNS = ["Price", "Units_Sold", "Revenue", "Customer_Age"]


def load_dataset(file_path: str | Path) -> pd.DataFrame:
    """Load a CSV file and report basic file information."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Run 'python src/generate_dataset.py' "
            "from the project root to create it."
        )

    data = pd.read_csv(path)
    print(f"\nLoaded dataset: {path}")
    print(f"Dimensions: {data.shape[0]} rows x {data.shape[1]} columns")
    print("\nFirst five records:")
    print(data.head())
    return data


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Clean a sales dataframe while preserving valid source records."""
    cleaned = data.copy()

    print("\nMissing values before cleaning:")
    print(cleaned.isna().sum())
    print(f"Duplicate rows before cleaning: {cleaned.duplicated().sum()}")

    if "Order_ID" in cleaned.columns:
        cleaned = cleaned.drop_duplicates(subset=["Order_ID"], keep="first")
    else:
        cleaned = cleaned.drop_duplicates()

    if "Order_Date" in cleaned.columns:
        cleaned["Order_Date"] = pd.to_datetime(cleaned["Order_Date"], errors="coerce")

    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    text_columns = cleaned.select_dtypes(include=["object"]).columns
    cleaned[text_columns] = cleaned[text_columns].fillna("Unknown")

    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].fillna(cleaned[column].median())

    for column in ["Price", "Units_Sold"]:
        if column in cleaned.columns:
            invalid_count = int((cleaned[column] < 0).sum())
            print(f"Negative {column} values found: {invalid_count}")
            cleaned = cleaned.loc[cleaned[column] >= 0]

    if "Price" in cleaned.columns and "Units_Sold" in cleaned.columns:
        cleaned["Revenue"] = cleaned["Price"] * cleaned["Units_Sold"]

    if "Order_Date" in cleaned.columns:
        cleaned = cleaned.loc[cleaned["Order_Date"].notna()]

    print(f"\nDimensions after cleaning: {cleaned.shape[0]} rows x {cleaned.shape[1]} columns")
    print(f"Missing values after cleaning: {int(cleaned.isna().sum().sum())}")
    return cleaned.reset_index(drop=True)


def save_cleaned_data(data: pd.DataFrame, file_path: str | Path) -> None:
    """Save cleaned data to CSV."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(path, index=False)
    print(f"Saved cleaned dataset: {path}")
