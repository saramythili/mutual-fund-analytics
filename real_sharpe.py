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

    if len(returns) < 20:
        continue

    annual_return = (
        returns.mean() * 252
    )

    annual_vol = (
        returns.std() * np.sqrt(252)
    )

    sharpe = (
        annual_return - RF
    ) / annual_vol

    results.append(
        [fund, sharpe]
    )

out = pd.DataFrame(
    results,
    columns=[
        "amfi_code",
        "sharpe_ratio"
    ]
)

out = out.sort_values(
    "sharpe_ratio",
    ascending=False
)

out.to_csv(
    "reports/real_sharpe.csv",
    index=False
)

print("Saved: reports/real_sharpe.csv")