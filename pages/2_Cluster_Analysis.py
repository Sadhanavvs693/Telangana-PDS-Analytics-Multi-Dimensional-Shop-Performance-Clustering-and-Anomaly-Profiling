
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cluster Analysis | Telangana PDS",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("outputs/final_pds_shop_clusters.csv")

try:
    pds_data = load_data()
except FileNotFoundError:
    st.error("Dataset not found. Check the CSV location.")
    st.stop()

# --------------------------------------------------
# CLUSTER NAMES
# --------------------------------------------------

cluster_names = {
    0: "Stable Moderate-Activity",
    1: "High-Activity High-Portability",
    2: "Low-Activity Low-Portability",
    3: "High-Demand High-Portability",
    4: "Moderate-Activity High-Portability"
}

cluster_descriptions = {
    0: "Shops with moderate transaction activity, relatively low portability and stable transaction patterns.",
    1: "Shops with high monthly transaction activity and high portability.",
    2: "Shops with lower monthly transaction activity, low portability and relatively stable patterns.",
    3: "A small group with high transaction volatility and high portability. These shops may need further investigation.",
    4: "Shops with moderate transaction activity, high portability and greater transaction variability."
}

pds_data["Cluster_Name"] = (
    pds_data["Cluster"].map(cluster_names)
)

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("FPS Shop Behavioral Cluster Analysis")

st.markdown("""
K-Means clustering identifies groups of Fair Price Shops
based on monthly transaction activity, portability and
transaction volatility.
""")

st.divider()

# --------------------------------------------------
# CLUSTER FILTER
# --------------------------------------------------

selected_cluster = st.selectbox(
    "Select Behavioral Cluster",
    ["All Clusters"] + sorted(pds_data["Cluster"].dropna().unique().tolist())
)

if selected_cluster == "All Clusters":
    filtered_data = pds_data.copy()
else:
    filtered_data = pds_data[
        pds_data["Cluster"] == selected_cluster
    ]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("Cluster Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Shops",
    f"{filtered_data['shopNo'].nunique():,}"
)

col2.metric(
    "Average Monthly Transactions",
    f"{filtered_data['Average_Monthly_Transactions'].mean():,.2f}"
)

col3.metric(
    "Average Portability",
    f"{filtered_data['Average_Portability'].mean() * 100:.2f}%"
)

st.divider()

# --------------------------------------------------
# CLUSTER DISTRIBUTION
# --------------------------------------------------

st.subheader("Cluster Distribution")

cluster_summary = (
    pds_data.groupby("Cluster")
    .agg(
        Shop_Count=("shopNo", "nunique"),
        Average_Monthly_Transactions=(
            "Average_Monthly_Transactions", "mean"
        ),
        Average_Portability=("Average_Portability", "mean"),
        Average_Transaction_CV=("Transaction_CV", "mean"),
        Average_Months_Active=("Months_Active", "mean")
    )
    .reset_index()
)

cluster_summary["Cluster_Name"] = (
    cluster_summary["Cluster"].map(cluster_names)
)

cluster_summary["Shop_Percentage"] = (
    cluster_summary["Shop_Count"]
    / pds_data["shopNo"].nunique() * 100
)

fig1 = px.pie(
    cluster_summary,
    names="Cluster_Name",
    values="Shop_Count",
    hole=0.45,
    title="Distribution of Shops Across Five Behavioral Clusters"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# CLUSTER PERSONA DESCRIPTIONS
# --------------------------------------------------

st.subheader("Behavioral Cluster Profiles")

for cluster_id in sorted(cluster_names):
    row = cluster_summary[
        cluster_summary["Cluster"] == cluster_id
    ].iloc[0]

    with st.expander(
        f"Cluster {cluster_id} – {cluster_names[cluster_id]}"
    ):
        st.write(cluster_descriptions[cluster_id])

        col1, col2, col3 = st.columns(3)

        col1.metric("Shops", f"{int(row['Shop_Count']):,}")
        col2.metric("Shop Percentage", f"{row['Shop_Percentage']:.2f}%")
        col3.metric(
            "Average Monthly Transactions",
            f"{row['Average_Monthly_Transactions']:.2f}"
        )

        st.write(
            f"Average Portability: "
            f"{row['Average_Portability'] * 100:.2f}%"
        )

        st.write(
            f"Average Transaction CV: "
            f"{row['Average_Transaction_CV']:.3f}"
        )

# --------------------------------------------------
# TRANSACTION ACTIVITY COMPARISON
# --------------------------------------------------

st.subheader("Monthly Transaction Activity by Cluster")

fig2 = px.bar(
    cluster_summary,
    x="Cluster_Name",
    y="Average_Monthly_Transactions",
    color="Cluster_Name",
    title="Average Monthly Transactions Across Clusters"
)

fig2.update_layout(showlegend=False, xaxis_tickangle=-25)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# PORTABILITY COMPARISON
# --------------------------------------------------

st.subheader("Portability Comparison")

fig3 = px.bar(
    cluster_summary,
    x="Cluster_Name",
    y="Average_Portability",
    color="Cluster_Name",
    title="Average Portability Ratio Across Clusters"
)

fig3.update_layout(showlegend=False, xaxis_tickangle=-25)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# TRANSACTION VOLATILITY COMPARISON
# --------------------------------------------------

st.subheader("Transaction Volatility Comparison")

fig4 = px.bar(
    cluster_summary,
    x="Cluster_Name",
    y="Average_Transaction_CV",
    color="Cluster_Name",
    title="Average Transaction Coefficient of Variation"
)

fig4.update_layout(showlegend=False, xaxis_tickangle=-25)

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------------------------
# CLUSTER SUMMARY TABLE
# --------------------------------------------------

st.subheader("Detailed Cluster Summary")

display_summary = cluster_summary.copy()

display_summary["Average_Portability"] *= 100

st.dataframe(
    display_summary.round(3),
    use_container_width=True
)

# --------------------------------------------------
# CLUSTER SHOP RECORDS
# --------------------------------------------------

st.subheader("Shop Records in Selected Cluster")

st.dataframe(
    filtered_data[
        [
            "distName_trans",
            "shopNo",
            "Cluster",
            "Cluster_Name",
            "Average_Monthly_Transactions",
            "Average_Portability",
            "Transaction_CV",
            "Months_Active"
        ]
    ].head(100),
    use_container_width=True
)
