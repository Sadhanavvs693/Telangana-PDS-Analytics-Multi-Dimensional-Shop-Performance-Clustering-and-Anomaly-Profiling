
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import pydeck as pdk
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Telangana PDS Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    project_dir = Path(__file__).resolve().parent

    shop_data = pd.read_csv(
        project_dir / "outputs" / "final_pds_shop_clusters.csv"
    )

    master_data = pd.read_csv(
        project_dir / "data_processed" / "telangana_pds_master.csv"
    )

    return shop_data, master_data

try:
    pds_data, master_data = load_data()

except FileNotFoundError:
    st.error("Required dataset not found. Check the project folders.")
    st.stop()
# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title(
    "Telangana PDS Analytics: Multi-Dimensional "
    "Shop Performance Clustering and Anomaly Profiling"
)

st.subheader("FPS Shop Performance Monitoring Dashboard")

st.markdown("""
An interactive analytical platform for monitoring Fair Price Shop
performance, transaction behavior, portability and shop clusters
across Telangana.
""")

st.divider()

# --------------------------------------------------
# SIDEBAR FILTER
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

# District filter
districts = sorted(
    pds_data["distName_trans"].dropna().unique()
)

selected_district = st.sidebar.selectbox(
    "Select District",
    ["All Districts"] + districts
)

# Year filter
years = sorted(
    master_data["year"].dropna().unique()
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    ["All Years"] + [int(year) for year in years]
)

# Apply district filter to shop-level data
if selected_district == "All Districts":
    filtered_data = pds_data.copy()
else:
    filtered_data = pds_data[
        pds_data["distName_trans"] == selected_district
    ]

# Apply district and year filters to monthly master data
if selected_district == "All Districts":
    filtered_master = master_data.copy()
else:
    filtered_master = master_data[
        master_data["distName_trans"] == selected_district
    ]

if selected_year != "All Years":
    filtered_master = filtered_master[
        filtered_master["year"] == selected_year
    ]

    # --------------------------------------------------
# YEAR-SPECIFIC SHOP METRICS
# --------------------------------------------------

year_shop_data = (
    filtered_master.groupby(
        ["distName_trans", "shopNo"]
    )
    .agg(
        Total_Transactions=("noOfTrans", "sum"),
        Average_Monthly_Transactions=("noOfTrans", "mean")
    )
    .reset_index()
)

# Attach existing K-Means cluster labels
year_shop_data = year_shop_data.merge(
    pds_data[
        ["distName_trans", "shopNo", "Cluster"]
    ].drop_duplicates(
        subset=["distName_trans", "shopNo"]
    ),
    on=["distName_trans", "shopNo"],
    how="left"
)

# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total FPS Shops",
    f"{year_shop_data['shopNo'].nunique():,}"
)

col2.metric(
    "Total Districts",
    f"{year_shop_data['distName_trans'].nunique():,}"
)

col3.metric(
    "Total Transactions",
    f"{year_shop_data['Total_Transactions'].sum():,.0f}"
)

col4.metric(
    "Average Monthly Transactions",
    f"{year_shop_data['Average_Monthly_Transactions'].mean():,.2f}"
)

st.divider()

# --------------------------------------------------
# CLUSTER DISTRIBUTION
# --------------------------------------------------

st.subheader("FPS Shop Cluster Distribution")

cluster_counts = (
    year_shop_data["Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

cluster_counts.columns = ["Cluster", "Shop_Count"]

fig = px.pie(
    cluster_counts,
    names="Cluster",
    values="Shop_Count",
    hole=0.45,
    title="Distribution of FPS Shops Across Five Clusters"
)

st.plotly_chart(fig, use_container_width=True)
# --------------------------------------------------
# DISTRICT-WISE SHOP DISTRIBUTION
# --------------------------------------------------

st.subheader("District-wise FPS Shop Distribution")

district_counts = (
    year_shop_data.groupby("distName_trans")["shopNo"]
    .nunique()
    .reset_index()
    .sort_values("shopNo", ascending=False)
)

district_counts.columns = ["District", "Shop_Count"]

fig2 = px.bar(
    district_counts,
    x="District",
    y="Shop_Count",
    title="Number of FPS Shops by District",
    color="Shop_Count",
    text="Shop_Count"
)

fig2.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# DATA PREVIEW
# --------------------------------------------------

st.subheader("Year-wise Shop Performance Preview")

st.dataframe(
    year_shop_data.head(20),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Data Source: Telangana Public Distribution System "
    "historical FPS and transaction datasets."
)