import pandas as pd
import numpy as np

def generate_climate_data():
    np.random.seed(42)

    # Create date range (5+ years)
    dates = pd.date_range(start="2015-01-01", periods=2000)

    # Temperature (seasonal + noise)
    temperature = (
        25
        + 10 * np.sin(np.linspace(0, 50, 2000))  # seasonal pattern
        + np.random.normal(0, 2, 2000)  # noise
    )

    # Rainfall (random but seasonal spikes)
    rainfall = (
        5
        + 5 * np.sin(np.linspace(0, 20, 2000))
        + np.random.normal(0, 2, 2000)
    )
    rainfall = np.clip(rainfall, 0, None)

    # Humidity (linked with rainfall)
    humidity = 60 + rainfall * 2 + np.random.normal(0, 5, 2000)

    # Create DataFrame
    df = pd.DataFrame({
        "date": dates,
        "temperature": temperature,
        "rainfall": rainfall,
        "humidity": humidity
    })

    # Add anomalies (extreme events)
    df.loc[300:310, "temperature"] += 12   # heatwave
    df.loc[1200:1210, "rainfall"] += 20   # heavy rainfall

    return df


if __name__ == "__main__":
    df = generate_climate_data()

    # Save dataset
    df.to_csv("data/raw/climate_data.csv", index=False)

    print("Dataset created successfully!")