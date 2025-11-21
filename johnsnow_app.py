import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# -----------------------------------------
# LOAD DATA (tanpa geopandas)
# -----------------------------------------
df_pumps = pd.read_csv("data/pumps.csv")
df_deaths = pd.read_csv("data/deaths.csv")

# Pastikan columns betul
df_pumps = df_pumps.rename(columns={"X coordinate": "lat", "Y coordinate": "lon"})
df_deaths = df_deaths.rename(columns={"X coordinate": "lat", "Y coordinate": "lon"})

# -----------------------------------------
# STREAMLIT UI
# -----------------------------------------
st.set_page_config(page_title="Cholera Map Dashboard", layout="wide")
st.title("🗺️ Interactive Cholera Deaths & Pump Dashboard")

st.sidebar.header("Map Layers")
show_pumps = st.sidebar.checkbox("Show Water Pumps", True)
show_deaths = st.sidebar.checkbox("Show Cholera Deaths", True)

# Auto center
center_lat = df_deaths["lat"].mean()
center_lon = df_deaths["lon"].mean()

# -----------------------------------------
# FOLIUM MAP
# -----------------------------------------
m = folium.Map(location=[center_lat, center_lon], zoom_start=16)

if show_deaths:
    for _, row in df_deaths.iterrows():
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=3,
            color="red",
            fill=True,
            fill_opacity=0.6,
            tooltip="Cholera Death"
        ).add_to(m)

if show_pumps:
    for _, row in df_pumps.iterrows():
        folium.Marker(
            location=[row["lat"], row["lon"]],
            icon=folium.Icon(color="blue", icon="tint", prefix="fa"),
            tooltip="Water Pump"
        ).add_to(m)

st_folium(m, width=900, height=600)

# -----------------------------------------
# Summary Section
# -----------------------------------------
st.subheader("📊 Data Summary")
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Cholera Deaths", len(df_deaths))

with col2:
    st.metric("Total Pump Locations", len(df_pumps))
