"""Interactive 3D iPhone sales analytics dashboard."""

import html
from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.dashboard_data import load_dashboard_data
from src.generate_dataset import generate_dataset

DATA_PATH = PROJECT_ROOT / "data" / "iphone_sales.csv"


@st.cache_data
def load_data(csv_content: bytes) -> pd.DataFrame:
    return load_dashboard_data(csv_content)


st.set_page_config(
    page_title="iPhone Intelligence",
    page_icon="◉",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
    :html, body, [class*="css"] { font-family: 'Manrope', sans-serif; }
    .stApp {
        background:
          radial-gradient(circle at 82% 8%, rgba(108,99,255,.18), transparent 24rem),
          radial-gradient(circle at 14% 90%, rgba(46,196,182,.10), transparent 22rem),
          #090d18;
        color: #edf1fb;
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] {
        background: rgba(13,18,34,.96);
        border-right: 1px solid rgba(255,255,255,.06);
    }
    [data-testid="stSidebar"] * { color: #cbd3e8; }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(25,33,57,.92), rgba(14,20,36,.92));
        border: 1px solid rgba(255,255,255,.075);
        border-radius: 18px;
        padding: 18px 20px 14px;
        box-shadow: 0 18px 38px rgba(0,0,0,.24), inset 0 1px rgba(255,255,255,.04);
        min-height: 126px;
    }
    [data-testid="stMetricValue"] { color: #fff; font-size: 27px; font-weight: 800; }
    [data-testid="stMetricLabel"] { color: #9eaac5; font-size: 12px; text-transform: uppercase; letter-spacing: .08em; }
    .block-container { max-width: 1480px; padding-top: 1.8rem; padding-bottom: 3rem; }
    h1, h2, h3 { color: #f7f9ff; letter-spacing: -.03em; }
    .eyebrow { color: #8e9ab7; font-size: 12px; letter-spacing: .16em; text-transform: uppercase; font-weight: 700; }
    .hero {
        display:flex; align-items:center; justify-content:space-between;
        margin: 0 0 20px;
    }
    .hero h1 { font-size: 35px; margin: 4px 0 2px; }
    .hero p { color:#929db8; margin:0; }
    .live-pill {
        border:1px solid rgba(69,215,183,.22); background:rgba(69,215,183,.08);
        color:#64dabd!important; border-radius:999px; padding:8px 12px;
        font-size:12px; font-weight:700;
    }
    .panel-title { color:#dde4f5; font-size:14px; font-weight:700; margin: 4px 0 10px; }
    .insight {
        background: linear-gradient(145deg, rgba(31,40,68,.9), rgba(16,22,39,.9));
        border:1px solid rgba(255,255,255,.07); border-radius:16px;
        padding:16px 18px; min-height:108px;
    }
    .insight small { color:#8793af; text-transform:uppercase; letter-spacing:.08em; }
    .insight b { display:block; color:#fff; font-size:17px; margin-top:8px; }
    [data-testid="stDataFrame"] { border-radius:14px; overflow:hidden; }
    .stTabs [data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid rgba(255,255,255,.06); }
    .stTabs [data-baseweb="tab"] { color:#8894ad; }
    .stTabs [aria-selected="true"] { color:#fff!important; border-bottom-color:#756cf5!important; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### ◉ iPhone Intelligence")
    st.caption("Sales command center")
    st.divider()

    data_source = st.radio(
        "DATA SOURCE",
        ("Project dataset", "Upload CSV"),
        help="Upload another sales CSV to update every dashboard chart and metric.",
    )
    uploaded_file = None
    if data_source == "Upload CSV":
        uploaded_file = st.file_uploader("SALES DATA CSV", type="csv")
        if uploaded_file is None:
            st.info("Upload a sales CSV to view its dashboard.")
            st.stop()
        csv_content = uploaded_file.getvalue()
    else:
        if st.button("Refresh project dataset", use_container_width=True):
            st.cache_data.clear()
            st.rerun()
        if not DATA_PATH.exists():
            generate_dataset(DATA_PATH)
        csv_content = DATA_PATH.read_bytes()

    try:
        data = load_data(csv_content)
    except (ValueError, UnicodeDecodeError, pd.errors.ParserError) as error:
        st.error(f"Could not load sales data: {error}")
        st.stop()

    st.divider()
    models = st.multiselect("IPHONE MODEL", sorted(data["iPhone_Model"].unique()))
    regions = st.multiselect("REGION", sorted(data["Region"].unique()))
    storage = st.multiselect("STORAGE", sorted(data["Storage_Variant"].unique()))
    cities = None
    if "City" in data.columns:
        cities = st.multiselect("CITY", sorted(data["City"].dropna().unique()))
    minimum_date = data["Order_Date"].min().date()
    maximum_date = data["Order_Date"].max().date()
    date_range = st.date_input(
        "DATE RANGE",
        value=(minimum_date, maximum_date),
        min_value=minimum_date,
        max_value=maximum_date,
    )
    st.divider()
    st.markdown("**Dataset status**")
    source_label = uploaded_file.name if uploaded_file is not None else DATA_PATH.name
    st.caption(f"{len(data):,} validated records · {source_label}")
    if st.button("Reset filters", use_container_width=True):
        st.rerun()

filtered = data.copy()
if models:
    filtered = filtered[filtered["iPhone_Model"].isin(models)]
if regions:
    filtered = filtered[filtered["Region"].isin(regions)]
if storage:
    filtered = filtered[filtered["Storage_Variant"].isin(storage)]
if cities:
    filtered = filtered[filtered["City"].isin(cities)]
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
    filtered = filtered[
        (filtered["Order_Date"] >= start_date)
        & (filtered["Order_Date"] < end_date + pd.Timedelta("1 day"))
    ]

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

st.markdown(
    """
    <div class="hero">
      <div>
        <div class="eyebrow">Executive overview</div>
        <h1>Sales Intelligence</h1>
        <p>Portfolio performance across models, markets and time</p>
      </div>
      <div class="live-pill">● &nbsp;LIVE DATA</div>
    </div>
    """,
    unsafe_allow_html=True,
)

total_revenue = float(filtered["Revenue"].sum())
total_units = int(filtered["Units_Sold"].sum())
total_orders = int(filtered["Order_ID"].nunique())
average_price = float(filtered["Price"].mean())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Net revenue", f"${total_revenue:,.0f}", f"{len(filtered):,} records")
c2.metric("Units sold", f"{total_units:,}", "All channels")
c3.metric("Orders", f"{total_orders:,}", "Validated")
c4.metric("Avg. selling price", f"${average_price:,.0f}", "Per transaction")

model_revenue = filtered.groupby("iPhone_Model", as_index=False)["Revenue"].sum()
model_units = filtered.groupby("iPhone_Model", as_index=False)["Units_Sold"].sum()
region_revenue = filtered.groupby("Region", as_index=False)["Revenue"].sum()
monthly = filtered.copy()
monthly["Month"] = monthly["Order_Date"].dt.to_period("M").astype(str)
monthly_revenue = monthly.groupby("Month", as_index=False)["Revenue"].sum()

chart_layout = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#9da8c2", family="Manrope"),
    margin=dict(l=8, r=8, t=55, b=8),
    legend=dict(orientation="h", y=1.08),
)

tab_overview, tab_trends, tab_customers, tab_3d, tab_details = st.tabs(
    ["Overview", "Trends", "Customers", "3D Explorer", "Data"]
)

with tab_overview:
    st.markdown('<div class="panel-title">Revenue & market performance</div>', unsafe_allow_html=True)
    left, right = st.columns([1.55, 1])

    monthly_fig = px.area(
        monthly_revenue,
        x="Month",
        y="Revenue",
        title="Monthly revenue",
        color_discrete_sequence=["#756cf5"],
    )
    monthly_fig.update_traces(
        line=dict(width=3),
        fillcolor="rgba(117,108,245,.20)",
    )
    monthly_fig.update_layout(**chart_layout, height=330)
    monthly_fig.update_xaxes(gridcolor="rgba(255,255,255,.05)")
    monthly_fig.update_yaxes(gridcolor="rgba(255,255,255,.05)", tickprefix="$")
    left.plotly_chart(monthly_fig, use_container_width=True)

    region_fig = px.bar(
        region_revenue.sort_values("Revenue", ascending=True),
        x="Revenue",
        y="Region",
        orientation="h",
        title="Revenue by region",
        color="Revenue",
        color_continuous_scale=["#334155", "#756cf5"],
    )
    region_fig.update_layout(**chart_layout, height=330, coloraxis_showscale=False)
    region_fig.update_xaxes(gridcolor="rgba(255,255,255,.05)", tickprefix="$")
    region_fig.update_yaxes(gridcolor="rgba(255,255,255,.0)")
    right.plotly_chart(region_fig, use_container_width=True)

    left, mid, right = st.columns([1.25, 1, 1])
    model_fig = px.bar(
        model_revenue.sort_values("Revenue", ascending=False),
        x="iPhone_Model",
        y="Revenue",
        title="Model revenue",
        color="Revenue",
        color_continuous_scale=["#3c4664", "#63d9c1"],
    )
    model_fig.update_layout(**chart_layout, height=330, coloraxis_showscale=False)
    model_fig.update_xaxes(tickangle=-35, gridcolor="rgba(255,255,255,0)")
    model_fig.update_yaxes(gridcolor="rgba(255,255,255,.05)", tickprefix="$")
    left.plotly_chart(model_fig, use_container_width=True)

    storage_sales = filtered["Storage_Variant"].value_counts().reset_index()
    storage_sales.columns = ["Storage", "Orders"]
    storage_fig = px.pie(
        storage_sales,
        names="Storage",
        values="Orders",
        title="Storage mix",
        hole=.68,
        color_discrete_sequence=["#756cf5", "#62cdb8", "#ef79a8", "#eebc66", "#5d83dc"],
    )
    storage_fig.update_layout(**chart_layout, height=330)
    storage_fig.update_traces(textinfo="percent", textfont_size=11)
    mid.plotly_chart(storage_fig, use_container_width=True)

    color_sales = filtered["Color"].value_counts().reset_index()
    color_sales.columns = ["Color", "Orders"]
    color_fig = px.bar(
        color_sales.head(8),
        x="Orders",
        y="Color",
        orientation="h",
        title="Most popular colors",
        color="Orders",
        color_continuous_scale=["#29344f", "#ef79a8"],
    )
    color_fig.update_layout(**chart_layout, height=330, coloraxis_showscale=False)
    color_fig.update_xaxes(gridcolor="rgba(255,255,255,.05)")
    right.plotly_chart(color_fig, use_container_width=True)

with tab_trends:
    st.markdown('<div class="panel-title">Sales momentum over time</div>', unsafe_allow_html=True)

    monthly = filtered.copy()
    monthly["Month"] = monthly["Order_Date"].dt.to_period("M").astype(str)
    monthly_trends = (
        monthly.groupby("Month", as_index=False)
        .agg(Revenue=("Revenue", "sum"), Units=("Units_Sold", "sum"), Orders=("Order_ID", "nunique"))
    )

    trend_left, trend_right = st.columns(2)

    units_fig = px.line(
        monthly_trends,
        x="Month",
        y="Units",
        title="Monthly units sold",
        markers=True,
        color_discrete_sequence=["#62cdb8"],
    )
    units_fig.update_layout(**chart_layout, height=340)
    units_fig.update_traces(line=dict(width=3))
    units_fig.update_xaxes(gridcolor="rgba(255,255,255,.05)")
    units_fig.update_yaxes(gridcolor="rgba(255,255,255,.05)")
    trend_left.plotly_chart(units_fig, use_container_width=True)

    orders_fig = px.bar(
        monthly_trends,
        x="Month",
        y="Orders",
        title="Monthly order volume",
        color="Orders",
        color_continuous_scale=["#334155", "#ef79a8"],
    )
    orders_fig.update_layout(**chart_layout, height=340, coloraxis_showscale=False)
    orders_fig.update_xaxes(gridcolor="rgba(255,255,255,.0)")
    orders_fig.update_yaxes(gridcolor="rgba(255,255,255,.05)")
    trend_right.plotly_chart(orders_fig, use_container_width=True)

    heatmap = filtered.copy()
    heatmap["Year"] = heatmap["Order_Date"].dt.year
    heatmap["Month_Name"] = heatmap["Order_Date"].dt.strftime("%b")
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    heatmap = (
        heatmap.groupby(["Year", "Month_Name"], as_index=False)["Revenue"].sum()
        .pivot(index="Year", columns="Month_Name", values="Revenue")
        .reindex(columns=month_order)
    )
    heatmap_fig = px.imshow(
        heatmap,
        aspect="auto",
        title="Revenue heatmap",
        labels={"x": "Month", "y": "Year", "color": "Revenue"},
        color_continuous_scale=["#171d32", "#756cf5", "#62cdb8"],
    )
    heatmap_fig.update_layout(**chart_layout, height=360)
    st.plotly_chart(heatmap_fig, use_container_width=True)

with tab_customers:
    st.markdown('<div class="panel-title">Customer and market segments</div>', unsafe_allow_html=True)

    customer_left, customer_right = st.columns(2)

    age_fig = px.histogram(
        filtered,
        x="Customer_Age",
        nbins=20,
        title="Customer age distribution",
        color_discrete_sequence=["#756cf5"],
    )
    age_fig.update_layout(**chart_layout, height=340)
    age_fig.update_xaxes(title="Age", gridcolor="rgba(255,255,255,.05)")
    age_fig.update_yaxes(title="Orders", gridcolor="rgba(255,255,255,.05)")
    customer_left.plotly_chart(age_fig, use_container_width=True)

    if "Customer_Gender" in filtered.columns:
        gender_sales = filtered.groupby("Customer_Gender", as_index=False)["Revenue"].sum()
        gender_fig = px.pie(
            gender_sales,
            names="Customer_Gender",
            values="Revenue",
            title="Revenue by customer gender",
            hole=.60,
            color_discrete_sequence=["#756cf5", "#62cdb8", "#ef79a8"],
        )
        gender_fig.update_layout(**chart_layout, height=340)
        gender_fig.update_traces(texttemplate="%{percent}", textposition="inside")
    else:
        gender_fig = px.pie(
            names=["Gender data unavailable"],
            values=[1],
            title="Revenue by customer gender",
            hole=.60,
            color_discrete_sequence=["#334155"],
        )
        gender_fig.update_layout(**chart_layout, height=340)
        gender_fig.update_traces(texttemplate="%{label}", textposition="inside")
    customer_right.plotly_chart(gender_fig, use_container_width=True)

    city_col, segment_col = st.columns(2)

    if "City" in filtered.columns:
        city_revenue = filtered.groupby("City", as_index=False)["Revenue"].sum()
        city_revenue = city_revenue.sort_values("Revenue", ascending=False).head(10)
        city_fig = px.bar(
            city_revenue,
            x="City",
            y="Revenue",
            title="Top 10 cities by revenue",
            color="Revenue",
            color_continuous_scale=["#334155", "#63d9c1"],
        )
        city_fig.update_layout(**chart_layout, height=350, coloraxis_showscale=False)
        city_fig.update_xaxes(tickangle=-35)
        city_fig.update_yaxes(tickprefix="$", gridcolor="rgba(255,255,255,.05)")
    else:
        city_fig = px.bar(
            region_revenue.sort_values("Revenue", ascending=False),
            x="Region",
            y="Revenue",
            title="Revenue by region",
            color_discrete_sequence=["#63d9c1"],
        )
        city_fig.update_layout(**chart_layout, height=350)
        city_fig.update_yaxes(tickprefix="$", gridcolor="rgba(255,255,255,.05)")
    city_col.plotly_chart(city_fig, use_container_width=True)

    model_mix = (
        filtered.groupby(["iPhone_Model", "Storage_Variant"], as_index=False)["Units_Sold"].sum()
    )
    mix_fig = px.bar(
        model_mix,
        x="iPhone_Model",
        y="Units_Sold",
        color="Storage_Variant",
        barmode="stack",
        title="Model and storage mix",
        color_discrete_sequence=["#756cf5", "#62cdb8", "#ef79a8", "#eebc66"],
    )
    mix_fig.update_layout(**chart_layout, height=350)
    mix_fig.update_xaxes(tickangle=-35)
    mix_fig.update_yaxes(gridcolor="rgba(255,255,255,.05)")
    segment_col.plotly_chart(mix_fig, use_container_width=True)

with tab_3d:
    st.markdown('<div class="panel-title">Interactive spatial analysis</div>', unsafe_allow_html=True)
    bubble = px.scatter_3d(
        filtered,
        x="Price",
        y="Units_Sold",
        z="Customer_Age",
        color="iPhone_Model",
        size="Revenue",
        size_max=19,
        hover_name="iPhone_Model",
        hover_data={"Price": ":$,.0f", "Units_Sold": True, "Customer_Age": True, "Revenue": ":$,.0f"},
        title="Price · volume · customer age",
        color_discrete_sequence=["#756cf5", "#62cdb8", "#ef79a8", "#eebc66", "#5d83dc", "#a5b4fc"],
    )
    bubble.update_layout(
        **chart_layout,
        height=520,
        scene=dict(
            bgcolor="rgba(0,0,0,0)",
            xaxis=dict(title="Price", backgroundcolor="#0d1322", gridcolor="#26304a"),
            yaxis=dict(title="Units sold", backgroundcolor="#0d1322", gridcolor="#26304a"),
            zaxis=dict(title="Customer age", backgroundcolor="#0d1322", gridcolor="#26304a"),
        ),
    )
    st.plotly_chart(bubble, use_container_width=True)

with tab_details:
    st.markdown('<div class="panel-title">Filtered transaction records</div>', unsafe_allow_html=True)
    display = filtered.sort_values("Order_Date", ascending=False)
    st.dataframe(
        display,
        use_container_width=True,
        hide_index=True,
        height=450,
        column_config={
            "Revenue": st.column_config.NumberColumn(format="$%.0f"),
            "Price": st.column_config.NumberColumn(format="$%.0f"),
            "Order_Date": st.column_config.DateColumn(format="MMM D, YYYY"),
        },
    )
    csv = display.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download filtered CSV",
        csv,
        "iphone_sales_filtered.csv",
        "text/csv",
        use_container_width=True,
    )

best_selling = model_units.sort_values("Units_Sold", ascending=False).iloc[0]["iPhone_Model"]
highest_revenue = model_revenue.sort_values("Revenue", ascending=False).iloc[0]["iPhone_Model"]
top_region = region_revenue.sort_values("Revenue", ascending=False).iloc[0]["Region"]
best_month = monthly_revenue.sort_values("Revenue", ascending=False).iloc[0]["Month"]

st.markdown('<div class="panel-title" style="margin-top:22px">Key insights</div>', unsafe_allow_html=True)
i1, i2, i3, i4 = st.columns(4)
insights = [
    ("TOP MODEL", best_selling),
    ("HIGHEST REVENUE", highest_revenue),
    ("LEADING REGION", top_region),
    ("PEAK MONTH", best_month),
]
for column, (label, value) in zip((i1, i2, i3, i4), insights):
    column.markdown(
        f'<div class="insight"><small>{label}</small><b>{html.escape(str(value))}</b></div>',
        unsafe_allow_html=True,
    )
