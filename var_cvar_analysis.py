import pandas as pd
import numpy as np
import os

# Create reports folder
os.makedirs("reports", exist_ok=True)

# Load NAV data
nav = pd.read_csv("data/processed/02_nav_history_clean.csv")

# Convert date
nav["date"] = pd.to_datetime(nav["date"])

# Sort
nav = nav.sort_values(["amfi_code", "date"])

# Daily returns
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

# Remove nulls
nav = nav.dropna()

results = []

for fund, group in nav.groupby("amfi_code"):

    returns = group["daily_return"]

    var95 = np.percentile(returns, 5)

    cvar95 = returns[returns <= var95].mean()

    results.append([
        fund,
        round(var95, 6),
        round(cvar95, 6)
    ])

report = pd.DataFrame(
    results,
    columns=["amfi_code", "VaR_95", "CVaR_95"]
)

report.to_csv(
    "reports/var_cvar_report.csv",
    index=False
)

print(report.head())

print("\nSaved:")
print("reports/var_cvar_report.csv")