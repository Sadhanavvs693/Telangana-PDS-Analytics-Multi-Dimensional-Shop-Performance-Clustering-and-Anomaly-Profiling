
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Anomaly Analysis | Telangana PDS",
    page_icon="🔍",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    project_dir = Path(__file__).resolve().parents[1]

    return pd.read_csv(
        project_dir / "outputs" / "final_pds_shop_clusters_geo.csv"
    )

pds_data = load_data()

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("FPS Shop Anomaly Analysis")

st.markdown("""
Identify unusual FPS shop behavior using DBSCAN density-based
clustering and transaction volatility.
""")

st.info(
    "DBSCAN noise indicates statistically unusual patterns. "
    "It does not establish fraud or misconduct."
)

st.divider()

# --------------------------------------------------
# DATA PREPARATION
# --------------------------------------------------

pds_data["DBSCAN_Cluster"] = pd.to_numeric(
    pds_data["DBSCAN_Cluster"],
    errors="coerce"
)

pds_data["Transaction_CV"] = pd.to_numeric(
    pds_data["Transaction_CV"],
    errors="coerce"
)

pds_data["Average_Portability"] = pd.to_numeric(
    pds_data["Average_Portability"],
    errors="coerce"
)

pds_data["Average_Monthly_Transactions"] = pd.to_numeric(
    pds_data["Average_Monthly_Transactions"],
    errors="coerce"
)

pds_data["Anomaly_Status"] = pds_data[
    "DBSCAN_Cluster"
].apply(
    lambda x: "Noise / Unusual" if x == -1 else "Density Cluster"
)

# --------------------------------------------------
# KPI METRICS
# --------------------------------------------------

st.subheader("Anomaly Overview")

total_shops = len(pds_data)

noise_shops = (
    pds_data["DBSCAN_Cluster"] == -1
).sum()

normal_shops = total_shops - noise_shops

noise_percentage = (
    noise_shops / total_shops * 100
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total FPS Shops",
    f"{total_shops:,}"
)

col2.metric(
    "DBSCAN Noise Shops",
    f"{noise_shops:,}"
)

col3.metric(
    "Density Cluster Shops",
    f"{normal_shops:,}"
)

col4.metric(
    "Noise Percentage",
    f"{noise_percentage:.2f}%"
)

st.divider()

# --------------------------------------------------
# DBSCAN CLUSTER DISTRIBUTION
# --------------------------------------------------

st.subheader("DBSCAN Cluster Distribution")

dbscan_counts = (
    pds_data["DBSCAN_Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

dbscan_counts.columns = [
    "DBSCAN_Cluster",
    "Shop_Count"
]

dbscan_counts["Cluster_Name"] = dbscan_counts[
    "DBSCAN_Cluster"
].apply(
    lambda x: "Noise (-1)" if x == -1 else f"Cluster {int(x)}"
)

fig = px.bar(
    dbscan_counts,
    x="Cluster_Name",
    y="Shop_Count",
    color="Cluster_Name",
    title="Number of Shops in Each DBSCAN Group",
    text="Shop_Count"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# NORMAL VS NOISE PROFILE
# --------------------------------------------------

st.subheader("Density Cluster vs Noise Shop Profile")

profile = pds_data.groupby(
    "Anomaly_Status"
).agg(
    Shop_Count=("shopNo", "count"),
    Average_Monthly_Transactions=(
        "Average_Monthly_Transactions", "mean"
    ),
    Average_Portability=(
        "Average_Portability", "mean"
    ),
    Average_Transaction_CV=(
        "Transaction_CV", "mean"
    ),
    Average_Months_Active=(
        "Months_Active", "mean"
    )
).reset_index()

st.dataframe(
    profile.round(3),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# TRANSACTION VOLATILITY
# --------------------------------------------------

st.subheader("Transaction Volatility Analysis")

fig_volatility = px.histogram(
    pds_data,
    x="Transaction_CV",
    color="Anomaly_Status",
    nbins=50,
    barmode="overlay",
    title="Distribution of Transaction Volatility"
)

st.plotly_chart(
    fig_volatility,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# PORTABILITY VS VOLATILITY
# --------------------------------------------------

st.subheader("Portability vs Transaction Volatility")

fig_scatter = px.scatter(
    pds_data,
    x="Average_Portability",
    y="Transaction_CV",
    color="Anomaly_Status",
    hover_data=[
        "distName_trans",
        "shopNo",
        "Average_Monthly_Transactions"
    ],
    title="Shop Behavior: Portability and Volatility",
    opacity=0.65
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)

st.divider()

# --------------------------------------------------
# HIGH VOLATILITY SHOP IDENTIFICATION
# --------------------------------------------------

st.subheader("High Volatility Shops")

volatility_threshold = pds_data[
    "Transaction_CV"
].quantile(0.95)

st.write(
    f"95th percentile transaction CV: "
    f"{volatility_threshold:.3f}"
)

high_volatility = pds_data[
    pds_data["Transaction_CV"] >= volatility_threshold
].sort_values(
    "Transaction_CV",
    ascending=False
)

st.metric(
    "Shops in Top 5% Volatility",
    f"{len(high_volatility):,}"
)

st.dataframe(
    high_volatility[
        [
            "distName_trans",
            "shopNo",
            "Average_Monthly_Transactions",
            "Average_Portability",
            "Transaction_CV",
            "Months_Active",
            "DBSCAN_Cluster"
        ]
    ].head(100),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# DBSCAN NOISE SHOPS
# --------------------------------------------------

st.subheader("DBSCAN Noise Shops")

noise_data = pds_data[
    pds_data["DBSCAN_Cluster"] == -1
].sort_values(
    "Transaction_CV",
    ascending=False
)

st.write(
    "These shops were classified as noise by DBSCAN "
    "using the selected density parameters."
)

st.dataframe(
    noise_data[
        [
            "distName_trans",
            "shopNo",
            "Average_Monthly_Transactions",
            "Average_Portability",
            "Transaction_CV",
            "Months_Active",
            "Cluster"
        ]
    ].head(100),
    use_container_width=True,
    hide_index=True
)

