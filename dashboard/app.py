import requests
import pandas as pd
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

API_URL = "http://127.0.0.1:8000/api/v1/events/latest"

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Smart Umbrella IoT Dashboard"),

    dcc.Interval(
        id="interval-component",
        interval=5000,   # Update every 5 seconds
        n_intervals=0
    ),

    dcc.Graph(id="temp-chart"),
    dcc.Graph(id="hum-chart"),
    dcc.Graph(id="dist-chart"),
    dcc.Graph(id="rain-prob-chart"),
])

def fetch_data():
    r = requests.get(API_URL)
    data = r.json()
    df = pd.DataFrame(data)
    return df

@app.callback(
    [
        Output("temp-chart", "figure"),
        Output("hum-chart", "figure"),
        Output("dist-chart", "figure"),
        Output("rain-prob-chart", "figure"),
    ],
    [Input("interval-component", "n_intervals")]
)
def update_charts(n):
    df = fetch_data()

    fig_temp = px.line(df, x="created_at", y="temperature", title="Temperature (°C)")
    fig_hum = px.line(df, x="created_at", y="humidity", title="Humidity (%)")
    fig_dist = px.line(df, x="created_at", y="distance_cm", title="Distance (cm)")
    fig_rain = px.line(
                df,
                x="created_at",
                y="rain_flag",
                title="Rain Probability (%)",
                markers=True)

    return fig_temp, fig_hum, fig_dist, fig_rain

if __name__ == "__main__":
    app.run(debug=True)
