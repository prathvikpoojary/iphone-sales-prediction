"""Main entry point for iPhone Sales Analysis."""

from pathlib import Path

from src.data_cleaning import clean_data, load_dataset, save_cleaned_data
from src.exploratory_analysis import (
    basic_summary,
    correlation_analysis,
    customer_analysis,
    get_business_insights,
    product_analysis,
    regional_analysis,
    sales_metrics,
    time_analysis,
)
from src.generate_dataset import generate_dataset
from src.visualizations import create_static_charts


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "data" / "iphone_sales.csv"
CLEANED_PATH = PROJECT_ROOT / "data" / "iphone_sales_cleaned.csv"
CHART_OUTPUT = PROJECT_ROOT / "outputs" / "charts"
REPORT_OUTPUT = PROJECT_ROOT / "outputs" / "reports"


def main() -> None:
    if not DATA_PATH.exists():
        print("No dataset found. Generating labeled simulated iPhone sales data...")
        generate_dataset(DATA_PATH)

    data = clean_data(load_dataset(DATA_PATH))
    save_cleaned_data(data, CLEANED_PATH)

    basic = basic_summary(data)
    print("\nDataset shape:", basic["shape"])
    print("Missing values:", basic["missing_values"])

    metrics = sales_metrics(data)
    print("\nSALES METRICS")
    for name, value in metrics.items():
        print(f"{name}: {value:,.2f}" if isinstance(value, float) else f"{name}: {value:,}")

    products = product_analysis(data)
    regions = regional_analysis(data)
    time = time_analysis(data)
    customers = customer_analysis(data)

    print("\nPRODUCT INSIGHTS")
    print("Best-selling model:", products["best_selling_model"])
    print("Highest-revenue model:", products["highest_revenue_model"])
    print("Most popular storage:", products["most_popular_storage"])
    print("Most popular color:", products["most_popular_color"])

    print("\nREGIONAL INSIGHTS")
    print("Top region:", regions["revenue_by_region"].index[0])
    if "best_city" in regions:
        print("Best city:", regions["best_city"])
    if "best_month" in time:
        print("Best month:", time["best_month"])

    if "gender_distribution" in customers:
        print("\nCustomer gender distribution:")
        print(customers["gender_distribution"])

    correlation = correlation_analysis(data)
    print("\nNumerical correlation matrix:")
    print(correlation.round(2))

    chart_files = create_static_charts(data, CHART_OUTPUT)
    print(f"\nCreated {len(chart_files)} charts in {CHART_OUTPUT}")

    insights = get_business_insights(data)
    REPORT_OUTPUT.mkdir(parents=True, exist_ok=True)
    report_lines = [
        "iPhone Sales Analysis Report",
        "==============================",
        f"Total Revenue: ${metrics['total_revenue']:,.2f}",
        f"Total Units Sold: {metrics['total_units_sold']:,}",
        f"Total Orders: {metrics['number_of_orders']:,}",
        f"Average Selling Price: ${metrics['average_selling_price']:,.2f}",
        f"Best-Selling iPhone: {insights['best_selling_model']}",
        f"Highest-Revenue iPhone: {insights['highest_revenue_model']}",
        f"Top-Performing Region: {insights['top_region']}",
        f"Most Popular Storage: {insights['most_popular_storage']}",
    ]
    if insights["best_month"]:
        report_lines.append(f"Best-Performing Month: {insights['best_month']}")

    report_lines += [
        "",
        "Business Recommendations:",
        f"- Prioritize inventory and promotions for {insights['best_selling_model']}.",
        f"- Protect and expand sales in the {insights['top_region']} region.",
        f"- Keep {insights['most_popular_storage']} stock levels aligned with customer demand.",
        "- Use regional and monthly trends to plan future campaigns.",
    ]
    (REPORT_OUTPUT / "analysis_report.txt").write_text("\n".join(report_lines), encoding="utf-8")
    print(f"Saved text report: {REPORT_OUTPUT / 'analysis_report.txt'}")


if __name__ == "__main__":
    main()
