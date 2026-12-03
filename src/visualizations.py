"""Create static Matplotlib/Seaborn charts and interactive Plotly charts."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")


def _save_figure(output_dir: Path, filename: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(output_dir / filename, dpi=150, bbox_inches="tight")
    plt.close()


def create_static_charts(data: pd.DataFrame, output_dir: str | Path) -> list[Path]:
    """Generate the main static charts and return their paths."""
    output_dir = Path(output_dir)
    created = []

    units = data.groupby("iPhone_Model")["Units_Sold"].sum().nlargest(10)
    plt.figure(figsize=(11, 6))
    sns.barplot(x=units.values, y=units.index, hue=units.index, palette="viridis", legend=False)
    plt.title("Top 10 iPhone Models by Units Sold")
    plt.xlabel("Units Sold")
    plt.ylabel("iPhone Model")
    created.append(output_dir / "top_models_units.png")
    _save_figure(output_dir, "top_models_units.png")

    revenue = data.groupby("iPhone_Model")["Revenue"].sum().nlargest(10)
    plt.figure(figsize=(11, 6))
    sns.barplot(x=revenue.values, y=revenue.index, hue=revenue.index, palette="crest", legend=False)
    plt.title("Top 10 iPhone Models by Revenue")
    plt.xlabel("Revenue")
    plt.ylabel("iPhone Model")
    _save_figure(output_dir, "top_models_revenue.png")
    created.append(output_dir / "top_models_revenue.png")

    region_revenue = data.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(x=region_revenue.index, y=region_revenue.values, hue=region_revenue.index, palette="rocket", legend=False)
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    _save_figure(output_dir, "revenue_by_region.png")
    created.append(output_dir / "revenue_by_region.png")

    monthly = data.groupby(data["Order_Date"].dt.to_period("M"))["Units_Sold"].sum()
    monthly.index = monthly.index.astype(str)
    plt.figure(figsize=(12, 5))
    plt.plot(monthly.index, monthly.values, marker="o", linewidth=2)
    plt.xticks(rotation=45)
    plt.title("Monthly Units Sold Trend")
    plt.xlabel("Month")
    plt.ylabel("Units Sold")
    _save_figure(output_dir, "monthly_sales_trend.png")
    created.append(output_dir / "monthly_sales_trend.png")

    monthly_revenue = data.groupby(data["Order_Date"].dt.to_period("M"))["Revenue"].sum()
    monthly_revenue.index = monthly_revenue.index.astype(str)
    plt.figure(figsize=(12, 5))
    plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green", linewidth=2)
    plt.xticks(rotation=45)
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    _save_figure(output_dir, "monthly_revenue_trend.png")
    created.append(output_dir / "monthly_revenue_trend.png")

    plt.figure(figsize=(11, 6))
    sns.boxplot(data=data, x="iPhone_Model", y="Units_Sold", hue="iPhone_Model", palette="muted", legend=False)
    plt.xticks(rotation=45, ha="right")
    plt.title("Units Sold Distribution by iPhone Model")
    plt.xlabel("iPhone Model")
    plt.ylabel("Units Sold")
    _save_figure(output_dir, "model_sales_distribution.png")
    created.append(output_dir / "model_sales_distribution.png")

    plt.figure(figsize=(9, 5))
    sns.countplot(data=data, x="Storage_Variant", hue="Storage_Variant", palette="coolwarm", legend=False)
    plt.title("Storage Variant Distribution")
    plt.xlabel("Storage Variant")
    plt.ylabel("Number of Orders")
    _save_figure(output_dir, "storage_distribution.png")
    created.append(output_dir / "storage_distribution.png")

    plt.figure(figsize=(9, 5))
    sns.countplot(data=data, x="Color", hue="Color", palette="deep", legend=False)
    plt.title("iPhone Color Popularity")
    plt.xlabel("Color")
    plt.ylabel("Number of Orders")
    _save_figure(output_dir, "color_popularity.png")
    created.append(output_dir / "color_popularity.png")

    plt.figure(figsize=(9, 6))
    sns.scatterplot(data=data, x="Price", y="Units_Sold", hue="iPhone_Model", alpha=0.7)
    plt.title("Price vs. Units Sold")
    plt.xlabel("Price")
    plt.ylabel("Units Sold")
    plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
    _save_figure(output_dir, "price_vs_units.png")
    created.append(output_dir / "price_vs_units.png")

    numeric = data.select_dtypes(include="number").corr()
    plt.figure(figsize=(10, 7))
    sns.heatmap(numeric, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
    plt.title("Numerical Correlation Heatmap")
    _save_figure(output_dir, "correlation_heatmap.png")
    created.append(output_dir / "correlation_heatmap.png")

    if "Customer_Age" in data.columns:
        plt.figure(figsize=(9, 5))
        sns.histplot(data=data, x="Customer_Age", bins=15, kde=True)
        plt.title("Customer Age Distribution")
        plt.xlabel("Age")
        plt.ylabel("Number of Customers")
        _save_figure(output_dir, "customer_age_distribution.png")
        created.append(output_dir / "customer_age_distribution.png")

    if "Customer_Gender" in data.columns:
        gender = data["Customer_Gender"].value_counts()
        plt.figure(figsize=(8, 5))
        plt.pie(gender.values, labels=gender.index, autopct="%1.1f%%", startangle=90)
        plt.title("Customer Gender Distribution")
        _save_figure(output_dir, "customer_gender_distribution.png")
        created.append(output_dir / "customer_gender_distribution.png")

    return created
