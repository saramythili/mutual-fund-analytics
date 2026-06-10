import pandas as pd
import numpy as np

RF = 0.065

df = pd.read_csv(
    "reports/real_daily_returns.csv"
)

results = []

for fund in df["amfi_code"].dropna().unique():

    returns = (
        df[df["amfi_code"] == fund]
        ["daily_return"]
        .dropna()
    )

    downside = returns[
        returns < 0
    ]

    if len(downside) < 10:
        continue

    annual_return = (
        returns.mean() * 252
    )

    downside_std = (
        downside.std()
        * np.sqrt(252)
    )

    sortino = (
        annual_return - RF
    ) / downside_std

    results.append(
        [fund, sortino]
    )

out = pd.DataFrame(
    results,
    columns=[
        "amfi_code",
        "sortino_ratio"
    ]
)

out.to_csv(
    "reports/real_sortino.csv",
    index=False
)

print("Saved: reports/real_sortino.csv")