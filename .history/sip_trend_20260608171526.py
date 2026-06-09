import pandas as pd
import plotly.express as px
import os

os.makedirs("reports", exist_ok=True)

sip = pd.read_csv(
    "data/processed/04_monthly_sip_inflows.csv"
)

print(sip.columns.tolist())

sip["date"] = pd.to_datetime(sip["date"])

fig = px.line(
    sip,
    x="date",
    y="sip_inflow_crore",
    title="Monthly SIP Inflow Trend (2022-2025)"
)

fig.write_html(
    "reports/sip_trend.html"
)

print("Saved: reports/sip_trend.html")