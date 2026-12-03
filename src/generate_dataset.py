"""Create a reproducible simulated iPhone sales dataset."""

from pathlib import Path

import numpy as np
import pandas as pd


MODELS = [
    ("iPhone 13", 699),
    ("iPhone 13 Pro", 999),
    ("iPhone 14", 799),
    ("iPhone 14 Plus", 899),
    ("iPhone 14 Pro", 1099),
    ("iPhone 15", 799),
    ("iPhone 15 Plus", 899),
    ("iPhone 15 Pro", 999),
    ("iPhone 15 Pro Max", 1199),
    ("iPhone 16", 799),
]

STORAGE_VARIANTS = ["128GB", "256GB", "512GB", "1TB"]
COLORS = ["Black", "White", "Blue", "Green", "Purple", "Red"]
REGIONS = ["North", "South", "East", "West", "Central"]
CITIES = {
    "North": ["New York", "Chicago", "Boston"],
    "South": ["Dallas", "Miami", "Atlanta"],
    "East": ["Washington", "Philadelphia", "Charlotte"],
    "West": ["Los Angeles", "San Francisco", "Seattle"],
    "Central": ["Denver", "Austin", "Kansas City"],
}


def generate_dataset(output_path: Path, record_count: int = 1500, seed: int = 42) -> pd.DataFrame:
    """Generate simulated transaction records and save them to CSV."""
    rng = np.random.default_rng(seed)
    rows = []

    start = pd.Timestamp("2023-01-01")
    end = pd.Timestamp("2025-12-31")
    date_range = (end - start).days

    for index in range(1, record_count + 1):
        model, base_price = MODELS[rng.integers(0, len(MODELS))]
        storage = rng.choice(STORAGE_VARIANTS, p=[0.35, 0.38, 0.22, 0.05])
        storage_surcharge = {"128GB": 0, "256GB": 100, "512GB": 250, "1TB": 500}[storage]
        price = base_price + storage_surcharge
        units_sold = int(rng.integers(1, 9))
        region = rng.choice(REGIONS)
        city = rng.choice(CITIES[region])
        order_date = start + pd.to_timedelta(int(rng.integers(0, date_range + 1)), unit="D")
        age = int(rng.integers(18, 66))
        gender = rng.choice(["Female", "Male", "Other"], p=[0.47, 0.50, 0.03])

        rows.append(
            {
                "Order_ID": f"IPH-{index:05d}",
                "Order_Date": order_date.strftime("%Y-%m-%d"),
                "iPhone_Model": model,
                "Storage_Variant": storage,
                "Color": rng.choice(COLORS),
                "Price": price,
                "Units_Sold": units_sold,
                "Revenue": price * units_sold,
                "Region": region,
                "City": city,
                "Customer_Age": age,
                "Customer_Gender": gender,
            }
        )

    data = pd.DataFrame(rows)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)
    print(f"Created simulated dataset: {output_path} ({len(data):,} records)")
    return data


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[1]
    generate_dataset(project_root / "data" / "iphone_sales.csv")
