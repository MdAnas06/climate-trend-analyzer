import plotly.express as px

def detect_anomalies(df):
    print("\n🚨 Detecting anomalies...")

    # Temperature thresholds
    temp_mean = df['temperature'].mean()
    temp_std = df['temperature'].std()

    df['temp_anomaly'] = (
        (df['temperature'] > temp_mean + 2*temp_std) |
        (df['temperature'] < temp_mean - 2*temp_std)
    )

    # Rainfall anomalies
    rain_mean = df['rainfall'].mean()
    rain_std = df['rainfall'].std()

    df['rain_anomaly'] = df['rainfall'] > rain_mean + 2*rain_std

    print("✅ Anomaly detection completed")

    return df


def plot_anomalies(df):
    fig = px.scatter(
        df,
        x='date',
        y='temperature',
        color=df['temp_anomaly'].map({True: "Anomaly", False: "Normal"}),
        title="🚨 Temperature Anomalies Detection"
    )

    fig.write_html("outputs/plots/temperature_anomalies.html")
    return fig