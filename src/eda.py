import plotly.express as px
import os

def plot_temperature(df):
    fig = px.line(
        df,
        x='date',
        y='temperature',
        title='🌡️ Temperature Trend Over Time'
    )
    fig.write_html("outputs/plots/temperature_trend.html")
    return fig


def plot_rainfall(df):
    fig = px.line(
        df,
        x='date',
        y='rainfall',
        title='🌧️ Rainfall Trend Over Time'
    )
    fig.write_html("outputs/plots/rainfall_trend.html")
    return fig


def plot_humidity(df):
    fig = px.line(
        df,
        x='date',
        y='humidity',
        title='💧 Humidity Trend Over Time'
    )
    fig.write_html("outputs/plots/humidity_trend.html")
    return fig
