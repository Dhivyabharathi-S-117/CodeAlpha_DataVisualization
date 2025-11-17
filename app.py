import dash
from dash import html, dcc

# Initialize app
app = dash.Dash(__name__, use_pages=True, suppress_callback_exceptions=True)
server = app.server  # for deployment if needed

# Dark theme colors
NAV_BG = "#0d1117"
NAV_TEXT = "#ffffff"
HIGHLIGHT = "#00CC96"

# Layout
app.layout = html.Div(
    style={
        "backgroundColor": "#111111",
        "minHeight": "100vh",
        "fontFamily": "Arial, sans-serif",
        "color": NAV_TEXT,
    },
    children=[
        # Header
        html.Div(
            style={
                "backgroundColor": NAV_BG,
                "padding": "15px 30px",
                "display": "flex",
                "justifyContent": "space-between",
                "alignItems": "center",
                "boxShadow": "0 2px 8px rgba(0,0,0,0.3)",
            },
            children=[
                html.H2("📊 Customer Churn Dashboard", style={"margin": 0, "color": HIGHLIGHT}),
                html.Div(
                    style={"display": "flex", "gap": "25px"},
                    children=[
                        dcc.Link("🏠 Overview", href="/", style={"color": NAV_TEXT, "textDecoration": "none", "fontWeight": "bold"}),
                        dcc.Link("💔 Churn Insights", href="/churn", style={"color": NAV_TEXT, "textDecoration": "none", "fontWeight": "bold"}),
                        dcc.Link("🤖 Model Results", href="/model_results", style={"color": NAV_TEXT, "textDecoration": "none", "fontWeight": "bold"}),
                    ]
                ),
            ]
        ),

        # Divider line
        html.Hr(style={"borderColor": "#333"}),

        # Page container (changes automatically)
        html.Div(dash.page_container, style={"padding": "20px"}),
    ]
)

# Run app
if __name__ == "__main__":
    app.run(debug=True)