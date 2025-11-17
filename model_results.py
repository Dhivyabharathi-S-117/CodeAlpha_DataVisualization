import dash
from dash import html, dcc
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# Register page
dash.register_page(__name__, path="/model_results", name="Model Results")

# 1️⃣ Load dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# 2️⃣ Preprocess data
# Convert categorical columns to numeric
df = df.dropna()
le = LabelEncoder()
for col in df.select_dtypes(include=['object']).columns:
    df[col] = le.fit_transform(df[col])

# 3️⃣ Feature selection
X = df.drop("Churn", axis=1)
y = df["Churn"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Scale features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# 4️⃣ Train model
model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# 5️⃣ Calculate metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

# Confusion Matrix
conf_matrix = confusion_matrix(y_test, y_pred)
labels = ["No Churn", "Churn"]

# 6️⃣ Confusion matrix heatmap
fig_conf = go.Figure(data=go.Heatmap(
    z=conf_matrix,
    x=labels,
    y=labels,
    colorscale="Viridis",
    showscale=True
))
fig_conf.update_layout(
    title="Confusion Matrix",
    xaxis_title="Predicted",
    yaxis_title="Actual",
    paper_bgcolor="#111111",
    plot_bgcolor="#111111",
    font=dict(color="white")
)

# 7️⃣ Metrics as gauge-style indicators
metrics = {
    "Accuracy": accuracy,
    "Precision": precision,
    "Recall": recall,
    "F1 Score": f1
}
colors = ["#00CC96", "#FFA15A", "#19D3F3", "#EF553B"]

fig_metrics = go.Figure()
for i, (metric, value) in enumerate(metrics.items()):
    fig_metrics.add_trace(go.Indicator(
        mode="gauge+number",
        value=value * 100,
        title={'text': metric},
        domain={'x': [i * 0.25, (i + 1) * 0.25], 'y': [0, 1]},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': colors[i]},
            'bgcolor': "black",
            'borderwidth': 2,
            'bordercolor': "gray"
        }
    ))
fig_metrics.update_layout(
    paper_bgcolor="#111111",
    font=dict(color="white"),
    height=400
)

# 8️⃣ Final dashboard layout
layout = html.Div(
    style={
        "backgroundColor": "#111111",
        "color": "white",
        "padding": "20px",
        "minHeight": "100vh"
    },
    children=[
        html.H2("🤖 Model Evaluation Results", style={"textAlign": "center", "color": "#00CC96"}),
        html.Div([
            html.H4("Model Performance Metrics", style={"textAlign": "center"}),
            dcc.Graph(figure=fig_metrics, style={"marginBottom": "40px"}),
            dcc.Graph(figure=fig_conf)
        ])
    ]
)