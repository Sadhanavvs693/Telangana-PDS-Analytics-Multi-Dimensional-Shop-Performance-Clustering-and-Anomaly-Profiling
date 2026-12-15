
import streamlit as st
import pandas as pd
import pydeck as pdk

from pathlib import Path

st.set_page_config(
    page_title="Geospatial Analysis | Telangana PDS",
    page_icon="🗺️",
    layout="wide"
)

# Load datasets
@st.cache_data
def load_data():
    project_dir = Path(__file__).resolve().parents[1]

    # All shops, including those without coordinates
    all_shops = pd.read_csv(
        project_dir / "outputs" / "final_pds_shop_clusters.csv"
    )

    # Shops with available coordinates
    geo_data = pd.read_csv(
        project_dir / "outputs" / "final_pds_shop_clusters_geo.csv"
    )

    return all_shops, geo_data


all_shops, pds_data = load_data()

st.title("Geospatial Analysis of FPS Shops")

st.markdown("""
Explore the geographical distribution of Fair Price Shops
across Telangana using their K-Means behavioral clusters.
""")

st.divider()

# Prepare map data
map_data = pds_data.copy()

map_data["latitude"] = pd.to_numeric(
    map_data["latitude"], errors="coerce"
)

map_data["longitude"] = pd.to_numeric(
    map_data["longitude"], errors="coerce"
)

map_data = map_data.dropna(
    subset=["latitude", "longitude"]
).copy()

# Keep coordinates within Telangana's approximate bounds
map_data = map_data[
    map_data["latitude"].between(15.5, 20.0)
    & map_data["longitude"].between(77.0, 82.0)
].copy()

# Cluster colors
cluster_colors = {
    0: [31, 119, 180],
    1: [255, 127, 14],
    2: [44, 160, 44],
    3: [214, 39, 40],
    4: [148, 103, 189]
}

map_data["Cluster_Color"] = map_data["Cluster"].map(
    cluster_colors
)

map_data = map_data.dropna(
    subset=["Cluster_Color"]
).copy()

# Sidebar filters
st.sidebar.header("Map Filters")

districts = sorted(
    map_data["distName_trans"].dropna().unique()
)

selected_district = st.sidebar.selectbox(
    "Select District",
    ["All Districts"] + districts
)

clusters = sorted(
    map_data["Cluster"].dropna().unique()
)

selected_cluster = st.sidebar.selectbox(
    "Select Cluster",
    ["All Clusters"] + clusters
)

filtered_map = map_data.copy()

if selected_district != "All Districts":
    filtered_map = filtered_map[
        filtered_map["distName_trans"] == selected_district
    ]

if selected_cluster != "All Clusters":
    filtered_map = filtered_map[
        filtered_map["Cluster"] == selected_cluster
    ]

# KPIs
st.subheader("Geographical Coverage")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Mapped FPS Shops",
    f"{filtered_map['shopNo'].nunique():,}"
)

col2.metric(
    "Districts on Map",
    f"{filtered_map['distName_trans'].nunique():,}"
)

shops_without_coordinates = pds_data[
    pds_data["latitude"].isna() |
    pds_data["longitude"].isna()
].shape[0]

shops_without_coordinates = len(all_shops) - len(pds_data)

col3.metric(
    "Shops Without Coordinates",
    f"{shops_without_coordinates:,}"
)

st.divider()

# Interactive map
st.subheader("FPS Shop Locations by Cluster")

if filtered_map.empty:
    st.warning("No shops found for the selected filters.")

else:
    view_state = pdk.ViewState(
        latitude=filtered_map["latitude"].mean(),
        longitude=filtered_map["longitude"].mean(),
        zoom=6,
        pitch=0
    )

    layer = pdk.Layer(
        "ScatterplotLayer",
        data=filtered_map,
        get_position="[longitude, latitude]",
        get_fill_color="Cluster_Color",
        get_radius=100,
        radius_min_pixels=3,
        radius_max_pixels=8,
        pickable=True,
        auto_highlight=True
    )

    tooltip = {
        "html": """
        <b>District:</b> {distName_trans}<br/>
        <b>Shop Number:</b> {shopNo}<br/>
        <b>Cluster:</b> {Cluster}<br/>
        <b>Average Monthly Transactions:</b>
        {Average_Monthly_Transactions}<br/>
        <b>Average Portability:</b>
        {Average_Portability}
        """,
        "style": {
            "backgroundColor": "steelblue",
            "color": "white"
        }
    }

    deck = pdk.Deck(
        layers=[layer],
        initial_view_state=view_state,
        tooltip=tooltip,
        map_style=None
    )

    st.pydeck_chart(
        deck,
        use_container_width=True
    )

# Cluster legend
st.subheader("Cluster Legend")

cluster_names = {
    0: "Stable Moderate-Activity",
    1: "High-Activity High-Portability",
    2: "Low-Activity Low-Portability",
    3: "High-Demand High-Portability",
    4: "Moderate-Activity High-Portability"
}

for cluster_id, name in cluster_names.items():
    color = cluster_colors[cluster_id]

    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:10px;">
            <div style="
                width:16px;
                height:16px;
                background-color:rgb{tuple(color)};
                border-radius:50%;">
            </div>
            <span>Cluster {cluster_id} – {name}</span>
        </div>
        """,
        unsafe_allow_html=True
    )

# Map data table
st.subheader("Mapped FPS Shop Records")

st.dataframe(
    filtered_map[
        [
            "distName_trans",
            "shopNo",
            "latitude",
            "longitude",
            "Cluster",
            "Average_Monthly_Transactions",
            "Average_Portability"
        ]
    ].head(100),
    use_container_width=True
)
