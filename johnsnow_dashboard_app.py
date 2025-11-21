import streamlit as st
import pandas as pd
import geopandas as gpd
import folium
from streamlit_folium import st_folium


# -----------------------------------------
# LOAD DATA
# -----------------------------------------
df_pumps = pd.read_csv("data/pumps.csv")
df_deaths = pd.read_csv("data/deaths.csv")

gdf_pumps = gpd.GeoDataFrame(
    df_pumps,
    geometry=gpd.points_from_xy(df_pumps["Y coordinate"], df_pumps["X coordinate"]),
    crs="EPSG:4326"
)

gdf_deaths = gpd.GeoDataFrame(
    df_deaths,
    geometry=gpd.points_from_xy(df_deaths["Y coordinate"], df_deaths["X coordinate"]),
    crs="EPSG:4326"
)

# -----------------------------------------
# STREAMLIT UI
# -----------------------------------------
st.set_page_config(page_title="Cholera Map Dashboard", layout="wide")

st.title("🗺️ Interactive Cholera Deaths & Pump Dashboard")

st.sidebar.header("Map Layers")
show_pumps = st.sidebar.checkbox("Show Water Pumps", True)
show_deaths = st.sidebar.checkbox("Show Cholera Deaths", True)

# Auto center map
center_lat = gdf_deaths.geometry.y.mean()
center_lon = gdf_deaths.geometry.x.mean()

# -----------------------------------------
# FOLIUM MAP
# -----------------------------------------
m = folium.Map(location=[center_lat, center_lon], zoom_start=16)

if show_deaths:
    for _, row in gdf_deaths.iterrows():
        folium.CircleMarker(
            location=[row.geometry.y, row.geometry.x],
            radius=3,
            color="red",
            fill=True,
            fill_opacity=0.6,
            tooltip="Cholera Death"
        ).add_to(m)

if show_pumps:
    for _, row in gdf_pumps.iterrows():
        folium.Marker(
            location=[row.geometry.y, row.geometry.x],
            icon=folium.Icon(color="blue", icon="tint", prefix="fa"),
            tooltip="Water Pump"
        ).add_to(m)

# Display map
st_folium(m, width=900, height=600)

# -----------------------------------------
# Summary Section
# -----------------------------------------
st.subheader("📊 Data Summary")
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Cholera Deaths", len(gdf_deaths))

with col2:
    st.metric("Total Pump Locations", len(gdf_pumps))


