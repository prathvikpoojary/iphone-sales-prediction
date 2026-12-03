"""Beginner-friendly exploratory and business analysis functions."""

import pandas as pd


def basic_summary(data: pd.DataFrame) -> dict:
    """Return key dataset quality and structure information."""
    return {
        "shape": data.shape,
        "columns": list(data.columns),
        "dtypes": data.dtypes.astype(str).to_dict(),
        "missing_values": data.isna().sum().to_dict(),
        "duplicate_rows": int(data.duplicated().sum()),
    }


def sales_metrics(data: pd.DataFrame) -> dict:
    """Calculate headline sales metrics."""
    return {
        "total_revenue": float(data["Revenue"].sum()),
        "total_units_sold": int(data["Units_Sold"].sum()),
        "average_selling_price": float(data["Price"].mean()),
        "number_of_orders": int(data["Order_ID"].nunique()) if "Order_ID" in data else len(data),
        "average_revenue_per_order": float(data["Revenue"].mean()),
    }


def product_analysis(data: pd.DataFrame) -> dict:
    """Find the best-selling and highest-revenue products."""
    units = data.groupby("iPhone_Model")["Units_Sold"].sum()
    revenue = data.groupby("iPhone_Model")["Revenue"].sum()
    storage = data["Storage_Variant"].value_counts()
    colors = data["Color"].value_counts()
    average_price = data.groupby("iPhone_Model")["Price"].mean()
    return {
        "best_selling_model": units.idxmax(),
        "best_selling_units": int(units.max()),
        "highest_revenue_model": revenue.idxmax(),
        "highest_revenue": float(revenue.max()),
        "most_popular_storage": storage.idxmax(),
        "most_popular_storage_count": int(storage.max()),
        "most_popular_color": colors.idxmax(),
        "most_popular_color_count": int(colors.max()),
        "average_price_by_model": average_price,
        "units_by_model": units,
        "revenue_by_model": revenue,
    }


def regional_analysis(data: pd.DataFrame) -> dict:
    """Calculate regional and city-level performance."""
    result = {
        "revenue_by_region": data.groupby("Region")["Revenue"].sum().sort_values(ascending=False),
        "units_by_region": data.groupby("Region")["Units_Sold"].sum().sort_values(ascending=False),
    }
    if "City" in data.columns:
        city_revenue = data.groupby("City")["Revenue"].sum().sort_values(ascending=False)
        result["best_city"] = city_revenue.index[0]
        result["best_city_revenue"] = float(city_revenue.iloc[0])
    return result


def time_analysis(data: pd.DataFrame) -> dict:
    """Calculate monthly and yearly trends."""
    result = {}
    if "Order_Date" not in data.columns:
        return result

    data = data.copy()
    data["Year"] = data["Order_Date"].dt.year
    data["Month"] = data["Order_Date"].dt.month
    data["Month_Name"] = data["Order_Date"].dt.strftime("%B")

    monthly_units = data.groupby(["Year", "Month"])["Units_Sold"].sum()
    monthly_revenue = data.groupby(["Year", "Month"])["Revenue"].sum()
    monthly_names = data.groupby(["Year", "Month"])["Month_Name"].first()

    if not monthly_units.empty:
        month_key = monthly_units.idxmax()
        result["best_month"] = f"{monthly_names.loc[month_key]} {month_key[0]}"
        result["best_month_units"] = int(monthly_units.max())

    result["monthly_units"] = monthly_units
    result["monthly_revenue"] = monthly_revenue
    result["yearly_units"] = data.groupby("Year")["Units_Sold"].sum()
    result["yearly_revenue"] = data.groupby("Year")["Revenue"].sum()
    return result


def correlation_analysis(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate correlations for numeric columns."""
    return data.select_dtypes(include="number").corr()


def customer_analysis(data: pd.DataFrame) -> dict:
    """Summarize customer fields only when they exist in the dataset."""
    result = {}
    if "Customer_Age" in data.columns:
        result["age_summary"] = data["Customer_Age"].describe()
    if "Customer_Gender" in data.columns:
        result["gender_distribution"] = data["Customer_Gender"].value_counts()
    return result


def get_business_insights(data: pd.DataFrame) -> dict:
    """Collect the key business insights used by the main program and dashboard."""
    products = product_analysis(data)
    regions = regional_analysis(data)
    time = time_analysis(data)
    return {
        "best_selling_model": products["best_selling_model"],
        "highest_revenue_model": products["highest_revenue_model"],
        "top_region": str(regions["revenue_by_region"].index[0]),
        "best_month": time.get("best_month"),
        "most_popular_storage": products["most_popular_storage"],
    }
