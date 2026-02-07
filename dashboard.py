import streamlit as st
import pandas as pd
import pydeck as pdk
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Set Page Config
st.set_page_config(page_title="NYC Congestion Audit 2025", layout="wide")

st.title("🚖 NYC Congestion Pricing Audit (2025)")
st.markdown("### Executive Dashboard | Jan 2026")

# Load Data
DATA_DIR = "data/output"

@st.cache_data
def load_data():
    try:
        leakage = pd.read_csv(os.path.join(DATA_DIR, "leakage_audit.csv"))
        border = pd.read_csv(os.path.join(DATA_DIR, "border_effect.csv"))
        velocity = pd.read_csv(os.path.join(DATA_DIR, "velocity_heatmap.csv"))
        economics = pd.read_csv(os.path.join(DATA_DIR, "economics.csv"))
        elasticity = pd.read_csv(os.path.join(DATA_DIR, "rain_elasticity.csv"))
        return leakage, border, velocity, economics, elasticity
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None, None, None, None

leakage, border, velocity, economics, elasticity = load_data()

if leakage is not None:
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🗺️ The Map (Border Effect)", "🏎️ The Flow (Velocity)", "💸 The Economics", "☔ The Rain Tax"])

    with tab1:
        st.header("The Border Effect")
        st.markdown("Hypothesis: Passengers are ending trips just outside the zone to avoid the toll.")
        
        # Merge with coordinates (Simple Lookup for demo)
        # In real app, would use specific lat/lon for zones.
        # For this assignment, we use a simple scatter map or random coords anchored to NYC for the mock data.
        # Let's map DOLocationIDs to lat/lon approximately.
        
        # Mock Coords for Border Zones
        border_zones = border.copy()
        # Add slight jitter to NYC center (40.75, -73.98) for visualization
        import numpy as np
        np.random.seed(42)
        border_zones['lat'] = 40.75 + np.random.uniform(-0.05, 0.05, len(border_zones))
        border_zones['lon'] = -73.98 + np.random.uniform(-0.05, 0.05, len(border_zones))
        
        # Color by % Change
        # Green = Increase, Red = Decrease (or vice versa depending on perspective)
        # High increase in dropoffs outside zone = "Leakage" -> Red/Alarming?
        
        layer = pdk.Layer(
            "ScatterplotLayer",
            border_zones,
            get_position='[lon, lat]',
            get_color='[200, 30, 0, 160]',
            get_radius='pct_change * 20', # Radius based on magnitude of change
            pickable=True,
        )
        
        view_state = pdk.ViewState(latitude=40.75, longitude=-73.98, zoom=11, pitch=0)
        
        r = pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip={"text": "Zone: {DOLocationID}\nChange: {pct_change}%"})
        st.pydeck_chart(r)
        
        st.dataframe(border.head())

    with tab2:
        st.header("Congestion Velocity Heatmap")
        st.markdown("Did the toll speed up traffic inside the zone?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Q1 2024 (Before)")
            v24 = velocity[velocity['year'] == 2024]
            if not v24.empty:
                pivot_24 = v24.pivot(index='day_of_week', columns='hour_of_day', values='avg_speed')
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(pivot_24, cmap="RdYlGn", annot=False, ax=ax)
                st.pyplot(fig)
            else:
                st.warning("No 2024 data available.")

        with col2:
            st.subheader("Q1 2025 (After)")
            v25 = velocity[velocity['year'] == 2025]
            if not v25.empty:
                pivot_25 = v25.pivot(index='day_of_week', columns='hour_of_day', values='avg_speed')
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(pivot_25, cmap="RdYlGn", annot=False, ax=ax)
                st.pyplot(fig)
            else:
                st.warning("No 2025 data available.")

    with tab3:
        st.header("Tip 'Crowding Out' Analysis")
        st.markdown("Does the surcharge reduce driver tips?")
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=economics['month'], y=economics['avg_surcharge'], name="Avg Surcharge ($)", yaxis='y1'))
        fig.add_trace(go.Scatter(x=economics['month'], y=economics['avg_tip_pct'], name="Avg Tip %", yaxis='y2', mode='lines+markers'))
        
        fig.update_layout(
            title="Monthly Surcharge vs Tip %",
            yaxis=dict(title="Surcharge ($)", side="left"),
            yaxis2=dict(title="Tip %", side="right", overlaying="y"),
            xaxis=dict(title="Month")
        )
        st.plotly_chart(fig)

    with tab4:
        st.header("The Rain Tax Elasticity")
        st.markdown("How does weather impact demand?")
        
        fig = px.scatter(elasticity, x="precipitation_sum", y="trip_count", 
                         title="Daily Trip Count vs Precipitation",
                         labels={"precipitation_sum": "Precipitation (mm)", "trip_count": "Trips"})
        st.plotly_chart(fig)
        
        correlation = elasticity['trip_count'].corr(elasticity['precipitation_sum'])
        st.metric("Rain Elasticity (Correlation)", f"{correlation:.2f}")

else:
    st.warning("Please run pipeline.py first to generate data.")
