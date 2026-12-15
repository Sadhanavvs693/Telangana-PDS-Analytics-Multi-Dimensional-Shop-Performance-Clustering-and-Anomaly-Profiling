
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Shop Performance | Telangana PDS",
    page_icon="🏪",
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

st.title("FPS Shop Performance Analysis")

st.markdown("""
Search for an individual Fair Price Shop and evaluate
its transaction activity, portability, utilization,
volatility and cluster performance.
""")

st.divider()

# --------------------------------------------------
# CLUSTER PERSONA
# --------------------------------------------------

cluster_names = {
    0: "Stable Moderate-Activity",
    1: "High-Activity High-Portability",
    2: "Low-Activity Low-Portability",
    3: "High-Demand High-Portability",
    4: "Moderate-Activity High-Portability"
}

pds_data["Cluster_Name"] = pds_data["Cluster"].map(
    cluster_names
)

# --------------------------------------------------
# SHOP SEARCH
# --------------------------------------------------

st.sidebar.header("Shop Search")

shop_options = (
    pds_data[["distName_trans", "shopNo"]]
    .drop_duplicates()
    .sort_values(["distName_trans", "shopNo"])
)

shop_options["Shop_Label"] = (
    shop_options["distName_trans"]
    + " - Shop "
    + shop_options["shopNo"].astype(str)
)

selected_shop = st.sidebar.selectbox(
    "Select FPS Shop",
    shop_options["Shop_Label"].tolist()
)

selected_details = shop_options[
    shop_options["Shop_Label"] == selected_shop
].iloc[0]

shop = pds_data[
    (pds_data["distName_trans"] == selected_details["distName_trans"]) &
    (pds_data["shopNo"] == selected_details["shopNo"])
]
# --------------------------------------------------
# SHOP DETAILS
# --------------------------------------------------

if not shop.empty:

    shop = shop.iloc[0]

    st.subheader("Selected Shop Details")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Shop Number",
        str(int(shop["shopNo"]))
    )

    col2.metric(
        "District",
        shop["distName_trans"]
    )

    col3.metric(
        "Cluster",
        f"Cluster {int(shop['Cluster'])}"
    )

    st.info(
        f"Behavioral Persona: {shop['Cluster_Name']}"
    )

    st.divider()

    # --------------------------------------------------
    # PERFORMANCE KPIs
    # --------------------------------------------------

    st.subheader("Shop Performance Indicators")

    col1, col2 = st.columns(2)

    col1.metric(
        "Total Transactions",
        f"{shop['Total_Transactions']:,.0f}"
    )

    col2.metric(
        "Average Monthly Transactions",
        f"{shop['Average_Monthly_Transactions']:,.2f}"
    )

    col3, col4 = st.columns(2)

    col3.metric(
        "Average Portability",
        f"{shop['Average_Portability'] * 100:.2f}%"
    )

    col4.metric(
        "Transaction Volatility (CV)",
        f"{shop['Transaction_CV']:.3f}"
    )

    col5, col6 = st.columns(2)

    col5.metric(
        "Months Active",
        f"{int(shop['Months_Active'])}"
    )

    col6.metric(
        "Average Utilization",
        f"{shop['Average_Utilization']:.2f}%"
    )

    st.divider()

    # --------------------------------------------------
    # CLUSTER COMPARISON
    # --------------------------------------------------

    st.subheader("Shop vs Cluster Average")

    cluster_data = pds_data[
        pds_data["Cluster"] == shop["Cluster"]
    ]

    comparison = pd.DataFrame({
        "Metric": [
            "Average Monthly Transactions",
            "Average Portability",
            "Transaction CV",
            "Average Utilization"
        ],

        "Selected Shop": [
            shop["Average_Monthly_Transactions"],
            shop["Average_Portability"],
            shop["Transaction_CV"],
            shop["Average_Utilization"]
        ],

        "Cluster Average": [
            cluster_data["Average_Monthly_Transactions"].mean(),
            cluster_data["Average_Portability"].mean(),
            cluster_data["Transaction_CV"].mean(),
            cluster_data["Average_Utilization"].mean()
        ]
    })

    st.dataframe(
        comparison.round(3),
        use_container_width=True,
        hide_index=True
    )

    comparison_chart = px.bar(
        comparison,
        x="Metric",
        y=["Selected Shop", "Cluster Average"],
        barmode="group",
        title="Individual Shop vs Cluster Average",
        height=450
    )

    st.plotly_chart(
        comparison_chart,
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
# ADDITIONAL SHOP INFORMATION
# --------------------------------------------------

st.subheader("Additional Shop Information")

col1, col2 = st.columns(2)

with col1:
    st.write(
        "**DBSCAN Cluster:**",
        int(shop["DBSCAN_Cluster"])
    )

with col2:
    st.write(
        "**Transaction Volatility (CV):**",
        f"{shop['Transaction_CV']:.3f}"
    )