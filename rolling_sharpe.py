import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

nav = pd.read_csv(
    "data/processed/02_nav_history_clean.csv"
)

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"]
       .pct_change()
)

top_funds = (
    nav["amfi_code"]
    .drop_duplicates()
    .head(5)
)

plt.figure(figsize=(14,8))

for fund in top_funds:

    temp = nav[
        nav["amfi_code"] == fund
    ].copy()

    rolling_sharpe = (
        temp["daily_return"]
        .rolling(90)
        .mean()
        /
        temp["daily_return"]
        .rolling(90)
        .std()
    ) * np.sqrt(252)

    plt.plot(
        temp["date"],
        rolling_sharpe,
        label=str(fund)
    )

plt.title("90-Day Rolling Sharpe Ratio")
plt.legend()

plt.savefig(
    "reports/rolling_sharpe_chart.png"
)

plt.show()

print("Saved:")
print("reports/rolling_sharpe_chart.png")