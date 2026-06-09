import pandas as pd
import plotly.express as px
import os

os.makedirs("reports", exist_ok=True)

sip = pd.read_csv(
    "data/processed/04_monthly_sip_inflows.csv"
)

# Convert month column
sip["month"] = pd.to_datetime(sip["month"])

fig = px.line(
    sip,
    x="month",
    y="sip_inflow_crore",
    title="Monthly SIP Inflow Trend (2022-2025)",
    markers=True
)

fig.write_html(
    "reports/sip_trend.html"
)

print("Saved: reports/sip_trend.html")