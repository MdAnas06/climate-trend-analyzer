import sys
import os
import streamlit as st
import pandas as pd

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.feature_engineering import add_time_features, add_season_feature
from src.eda import plot_temperature, plot_rainfall, plot_humidity
from src.anomaly_detection import detect_anomalies, plot_anomalies
from src.forecasting import forecast_temperature, plot_forecast

# Page config
st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

# Title
st.title("🌍 Climate Trend Analyzer Dashboard")

# Load data
df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)
df = add_time_features(df)
df = add_season_feature(df)

# Sidebar filters
st.sidebar.header("🔍 Filters")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(df['year'].unique())
)

filtered_df = df[df['year'] == selected_year]

# =====================
# 📊 EDA SECTION
# =====================
st.header("📊 Climate Trends")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌡️ Temperature Trend")
    fig_temp = plot_temperature(filtered_df)
    st.plotly_chart(fig_temp, use_container_width=True)

with col2:
    st.subheader("🌧️ Rainfall Trend")
    fig_rain = plot_rainfall(filtered_df)
    st.plotly_chart(fig_rain, use_container_width=True)

st.subheader("💧 Humidity Trend")
fig_hum = plot_humidity(filtered_df)
st.plotly_chart(fig_hum, use_container_width=True)

# =====================
# 🚨 ANOMALY SECTION
# =====================
st.header("🚨 Anomaly Detection")

df_anomaly = detect_anomalies(filtered_df)

st.write("### Detected Anomalies")
st.dataframe(df_anomaly[df_anomaly['temp_anomaly'] == True])

fig_anomaly = plot_anomalies(filtered_df)
st.plotly_chart(fig_anomaly, use_container_width=True)

# =====================
# 📈 FORECAST SECTION
# =====================
st.header("📈 Temperature Forecast")

forecast = forecast_temperature(df)

fig_forecast = plot_forecast(df, forecast)
st.plotly_chart(fig_forecast, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Python, Plotly, Streamlit")


