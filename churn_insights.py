import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

# Register this page with a specific path
dash.register_page(__name__, path="/churn", name="Churn Insights")

# Load dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Create visualizations
fig_pie = px.pie(
    df, 
    names="gender", 
    title="Churn by Gender", 
    color="gender",
    color_discrete_sequence=px.colors.qualitative.Dark2
)

fig_bar = px.bar(
    df, 
    x="Contract", 
    color="Churn", 
    title="Churn by Contract Type",
    color_discrete_sequence=["#EF553B", "#00CC96"]
)

# Page layout
layout = html.Div(
    style={
        "backgroundColor": "#111111",
        "color": "white",
        "padding": "20px",
        "minHeight": "100vh"
    },
    children=[
        html.H2("💔 Churn Insights", style={"textAlign": "center", "color": "#00CC96"}),
        html.Div([
            dcc.Graph(figure=fig_pie, style={"marginBottom": "40px"}),
            dcc.Graph(figure=fig_bar)
        ])
    ]
)