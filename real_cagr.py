import pandas as pd
import numpy as np

nav = pd.read_csv(
    "reports/real_daily_returns.csv"
)

nav["date"] = pd.to_datetime(nav["date"])

results = []

for fund in nav["amfi_code"].unique():

    temp = nav[
        nav["amfi_code"] == fund
    ].sort_values("date")

    start_nav = temp["nav"].iloc[0]
    end_nav = temp["nav"].iloc[-1]

    years = (
        temp["date"].max() -
        temp["date"].min()
    ).days / 365.25

    cagr = (
        (end_nav/start_nav)
        ** (1/years)
        - 1
    )

    results.append(
        [fund, cagr]
    )

out = pd.DataFrame(
    results,
    columns=[
        "amfi_code",
        "cagr"
    ]
)

out.to_csv(
    "reports/real_cagr.csv",
    index=False
)

print("Saved: reports/real_cagr.csv")