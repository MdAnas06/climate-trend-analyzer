import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import plotly.graph_objects as go

def forecast_temperature(df):
    print("\n📈 Starting ARIMA forecasting...")

    # Use only temperature
    data = df['temperature']

    # Build ARIMA model
    model = ARIMA(data, order=(2,1,2))
    model_fit = model.fit()

    # Forecast next 30 days
    forecast = model_fit.forecast(steps=30)

    print("✅ Forecasting completed")

    return forecast


def plot_forecast(df, forecast):
    # Create future dates
    last_date = df['date'].iloc[-1]
    future_dates = [last_date + pd.Timedelta(days=i) for i in range(1,31)]

    # Plot actual vs forecast
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df['date'],
        y=df['temperature'],
        mode='lines',
        name='Actual'
    ))

    fig.add_trace(go.Scatter(
        x=future_dates,
        y=forecast,
        mode='lines',
        name='Forecast'
    ))

    fig.update_layout(title="📈 Temperature Forecast (Next 30 Days)")

    fig.write_html("outputs/plots/forecast.html")

    return fig

