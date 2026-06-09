import pandas as pd
import plotly.express as px

nav = pd.read_csv(
    "data/processed/02_nav_history_clean.csv"
)

nav["date"] = pd.to_datetime(nav["date"])

# Sample first 10 schemes to avoid overcrowding
top_codes = nav["amfi_code"].unique()[:10]

filtered = nav[
    nav["amfi_code"].isin(top_codes)
]

fig = px.line(
    filtered,
    x="date",
    y="nav",
    color="amfi_code",
    title="NAV Trend Analysis"
)

fig.show()