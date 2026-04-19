from src.data_loader import load_data
from src.preprocessing import preprocess_data

print("STEP 1: loading data...")
df = load_data("data/raw/climate_data.csv")
print("Type after load:", type(df))

print("STEP 2: preprocessing...")
df = preprocess_data(df)
print("Type after preprocess:", type(df))

print("STEP 3: saving file...")
print("FINAL TYPE BEFORE SAVE:", type(df))

df.to_csv("data/processed/cleaned_climate_data.csv", index=False)

print("DONE")


from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import plot_temperature, plot_rainfall, plot_humidity

df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)

# Save cleaned data
df.to_csv("data/processed/cleaned_climate_data.csv", index=False)

# Generate plots
plot_temperature(df)
plot_rainfall(df)
plot_humidity(df)

print("\n✅ EDA completed. Plots saved in outputs/plots/")



from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import plot_temperature, plot_rainfall, plot_humidity
from src.feature_engineering import add_time_features, add_season_feature

# Load & preprocess
df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)

# Feature Engineering
df = add_time_features(df)
df = add_season_feature(df)

# Save processed data
df.to_csv("data/processed/cleaned_climate_data.csv", index=False)

# EDA
plot_temperature(df)
plot_rainfall(df)
plot_humidity(df)

print("\n✅ Feature Engineering + EDA completed")



from src.trend_analysis import (
    calculate_temperature_trend,
    yearly_trend,
    monthly_trend,
    seasonal_trend
)

# Existing steps
df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)
df = add_time_features(df)
df = add_season_feature(df)

# Trend Analysis
slope = calculate_temperature_trend(df)
yearly_trend(df)
monthly_trend(df)
seasonal_trend(df)

print(f"\n📊 Trend slope value: {slope}")


from src.anomaly_detection import detect_anomalies, plot_anomalies

# Existing steps
df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)
df = add_time_features(df)
df = add_season_feature(df)

# Anomaly Detection
df = detect_anomalies(df)
plot_anomalies(df)

# Save updated dataset
df.to_csv("data/processed/cleaned_climate_data.csv", index=False)

# Show anomaly count
print("\n🔍 Total Temperature Anomalies:", df['temp_anomaly'].sum())
print("🌧️ Total Rainfall Anomalies:", df['rain_anomaly'].sum())


from src.forecasting import forecast_temperature, plot_forecast

# Existing pipeline
df = load_data("data/raw/climate_data.csv")
df = preprocess_data(df)
df = add_time_features(df)
df = add_season_feature(df)

# Forecasting
forecast = forecast_temperature(df)
plot_forecast(df, forecast)


print("\n📊 Forecast Values:")
print(forecast.head())


