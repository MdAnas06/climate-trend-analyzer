import numpy as np
import plotly.express as px

# 🔹 Overall temperature trend
def calculate_temperature_trend(df):
    print("\n📈 Calculating temperature trend...")

    x = np.arange(len(df))
    y = df['temperature']

    slope = np.polyfit(x, y, 1)[0]

    if slope > 0:
        print("🔥 Temperature is increasing over time")
    elif slope < 0:
        print("❄️ Temperature is decreasing over time")
    else:
        print("➖ No significant change")

    return slope


# 🔹 Year-wise average temperature
def yearly_trend(df):
    yearly = df.groupby('year')['temperature'].mean().reset_index()

    fig = px.line(
        yearly,
        x='year',
        y='temperature',
        title='📅 Yearly Average Temperature'
    )

    fig.write_html("outputs/plots/yearly_temp_trend.html")
    return fig


# 🔹 Monthly temperature pattern
def monthly_trend(df):
    monthly = df.groupby('month')['temperature'].mean().reset_index()

    fig = px.line(
        monthly,
        x='month',
        y='temperature',
        title='📆 Monthly Temperature Pattern'
    )

    fig.write_html("outputs/plots/monthly_temp_trend.html")
    return fig


# 🔹 Seasonal analysis
def seasonal_trend(df):
    seasonal = df.groupby('season')['temperature'].mean().reset_index()

    fig = px.bar(
        seasonal,
        x='season',
        y='temperature',
        title='🌦️ Seasonal Temperature Comparison'
    )

    fig.write_html("outputs/plots/seasonal_temp_trend.html")
    return fig