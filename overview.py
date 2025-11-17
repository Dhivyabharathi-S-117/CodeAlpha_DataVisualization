import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

dash.register_page(__name__, path="/",name="Overview")

df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Handle missing data if any
df = df.dropna()

# Ensure proper column names
if "Churn" not in df.columns:
    # Some datasets use lowercase names
    df.rename(columns={col: "Churn" for col in df.columns if col.lower() == "churn"}, inplace=True)

# KPIs
total_customers = len(df)
churned = df[df["Churn"] == "Yes"].shape[0] if df["Churn"].dtype == object else df[df["Churn"] == 1].shape[0]
churn_rate = (churned / total_customers) * 100
avg_monthly_charges = df["MonthlyCharges"].mean() if "MonthlyCharges" in df.columns else 0
avg_tenure = df["tenure"].mean() if "tenure" in df.columns else 0

# KPI cards
def kpi_card(title, value, color):
    return html.Div(
        style={
            "backgroundColor": color,
            "padding": "20px",
            "borderRadius": "12px",
            "textAlign": "center",
            "color": "white",
            "fontWeight": "bold",
            "boxShadow": "0 4px 10px rgba(0,0,0,0.2)"
        },
        children=[
            html.H4(title),
            html.H2(f"{value}", style={"margin": "0"})
        ]
    )

# Graphs
fig_pie = px.pie(df, names="Churn", title="Customer Churn Distribution", color="Churn")
fig_contract = px.bar(df, x="Contract", color="Churn", title="Churn by Contract Type")
fig_internet = px.histogram(df, x="InternetService", color="Churn", barmode="group", title="Churn by Internet Service")

# Dark theme for all graphs
for fig in [fig_pie, fig_contract, fig_internet]:
    fig.update_layout(
        paper_bgcolor="#111111",
        plot_bgcolor="#111111",
        font=dict(color="white")
    )

# Layout
layout = html.Div(
    style={"backgroundColor": "#111111", "color": "white", "padding": "20px"},
    children=[
        html.H1("📊 Customer Churn Overview", style={"textAlign": "center", "color": "#00CC96"}),
        html.Br(),

        # KPI row
        html.Div(
            style={"display": "grid", "gridTemplateColumns": "repeat(4, 1fr)", "gap": "20px"},
            children=[
                kpi_card("Total Customers", f"{total_customers:,}", "#00CC96"),
                kpi_card("Churn Rate", f"{churn_rate:.2f}%", "#EF553B"),
                kpi_card("Avg Monthly Charges", f"${avg_monthly_charges:.2f}", "#19D3F3"),
                kpi_card("Avg Tenure (Months)", f"{avg_tenure:.1f}", "#FFA15A"),
            ]
        ),

        html.Br(),
        html.H3("📈 Insights", style={"textAlign": "center"}),
        html.Div(
            style={"display": "grid", "gridTemplateColumns": "repeat(3, 1fr)", "gap": "20px"},
            children=[
                dcc.Graph(figure=fig_pie),
                dcc.Graph(figure=fig_contract),
                dcc.Graph(figure=fig_internet)
            ]
        )
    ]
)