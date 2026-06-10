import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/09_portfolio_holdings.csv"
)

sector_weights = (
    df.groupby("sector")["weight_pct"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,10))

plt.pie(
    sector_weights,
    labels=sector_weights.index,
    autopct="%1.1f%%",
    wedgeprops={"width":0.4}
)

plt.title("Sector Allocation Across All Equity Funds")

plt.savefig(
    "reports/sector_allocation_donut.png"
)

plt.close()

print("Sector allocation chart saved successfully")