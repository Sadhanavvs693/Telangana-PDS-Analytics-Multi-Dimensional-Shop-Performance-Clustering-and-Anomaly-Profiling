
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="District Analysis | Telangana PDS",
    page_icon="📍",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    project_dir = Path(__file__).resolve().parents[1]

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
# PAGE HEADER
# --------------------------------------------------

st.title("District-wise PDS Analysis")
st.markdown("""
Explore FPS shop distribution, transaction performance,
portability patterns and commodity distribution across Telangana.
""")

st.divider()

# --------------------------------------------------
# DISTRICT FILTER
# --------------------------------------------------

districts = sorted(pds_data["distName_trans"].dropna().unique())

selected_district = st.selectbox(
    "Select District",
    ["All Districts"] + districts
)

if selected_district == "All Districts":
    filtered_data = pds_data.copy()
else:
    filtered_data = pds_data[
        pds_data["distName_trans"] == selected_district
    ]

# --------------------------------------------------
# DISTRICT SUMMARY
# --------------------------------------------------

district_summary = (
    filtered_data.groupby("distName_trans")
    .agg(
        Shop_Count=("shopNo", "nunique"),
        Total_Transactions=("Total_Transactions", "sum"),
        Average_Monthly_Transactions=(
            "Average_Monthly_Transactions", "mean"
        ),
        Average_Portability=("Average_Portability", "mean"),
        Average_Transaction_CV=("Transaction_CV", "mean")
    )
    .reset_index()
)

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.subheader("District Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Districts Analyzed",
    f"{filtered_data['distName_trans'].nunique():,}"
)

col2.metric(
    "FPS Shops",
    f"{filtered_data['shopNo'].nunique():,}"
)

col3.metric(
    "Total Transactions",
    f"{filtered_data['Total_Transactions'].sum():,.0f}"
)

st.divider()

# --------------------------------------------------
# TOTAL TRANSACTIONS BY DISTRICT
# --------------------------------------------------

st.subheader("Total Transactions by District")

transaction_chart = district_summary.sort_values(
    "Total_Transactions", ascending=False
)

fig1 = px.bar(
    transaction_chart,
    x="distName_trans",
    y="Total_Transactions",
    color="Total_Transactions",
    title="District-wise Total Transactions",
    labels={
        "distName_trans": "District",
        "Total_Transactions": "Total Transactions"
    }
)

fig1.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# AVERAGE MONTHLY TRANSACTIONS
# --------------------------------------------------

st.subheader("Average Monthly Transactions per Shop")

fig2 = px.bar(
    district_summary.sort_values(
        "Average_Monthly_Transactions", ascending=False
    ),
    x="distName_trans",
    y="Average_Monthly_Transactions",
    color="Average_Monthly_Transactions",
    title="Average Monthly Transactions by District",
    labels={
        "distName_trans": "District",
        "Average_Monthly_Transactions": "Average Monthly Transactions"
    }
)

fig2.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# PORTABILITY ANALYSIS
# --------------------------------------------------

st.subheader("District-wise Portability Rate")

fig3 = px.bar(
    district_summary.sort_values(
        "Average_Portability", ascending=False
    ),
    x="distName_trans",
    y="Average_Portability",
    color="Average_Portability",
    title="Average Portability Ratio by District",
    labels={
        "distName_trans": "District",
        "Average_Portability": "Average Portability Ratio"
    }
)

fig3.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# COMMODITY ANALYSIS
# --------------------------------------------------

commodity_columns = [
    "riceFsc",
    "riceAfsc",
    "riceAap",
    "wheat",
    "rgdal"
]

available_commodities = [
    col for col in commodity_columns
    if col in master_data.columns
]

if available_commodities:

    commodity_data = master_data.copy()

    # Apply the selected district filter
    if selected_district != "All Districts":
        commodity_data = commodity_data[
            commodity_data["distName_trans"] == selected_district
        ]

    commodity_summary = (
        commodity_data[available_commodities]
        .sum()
        .reset_index()
    )

    commodity_summary.columns = [
        "Commodity",
        "Total_Quantity"
    ]

    st.subheader("Commodity Distribution")

    fig4 = px.bar(
        commodity_summary.sort_values(
            "Total_Quantity", ascending=False
        ),
        x="Commodity",
        y="Total_Quantity",
        color="Total_Quantity",
        title="Commodity-wise Distribution",
        text="Total_Quantity"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

else:
    st.warning("Commodity columns are not available in the master dataset.")

# --------------------------------------------------
# DISTRICT COMPARISON TABLE
# --------------------------------------------------

st.subheader("District Performance Summary")

display_summary = district_summary.copy()

display_summary["Average_Portability"] *= 100

display_summary = display_summary.rename(
    columns={
        "distName_trans": "District",
        "Average_Portability": "Average_Portability_Percent"
    }
)

st.dataframe(
    display_summary.round(2),
    use_container_width=True
)
