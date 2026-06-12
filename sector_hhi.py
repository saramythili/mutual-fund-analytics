import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/09_portfolio_holdings.csv"
)

hhi = (
    df.groupby("amfi_code")["weight_pct"]
    .apply(
        lambda x: (x/100).pow(2).sum()
    )
    .reset_index()
)

hhi.columns = [
    "amfi_code",
    "HHI"
]

hhi = hhi.sort_values(
    "HHI",
    ascending=False
)

hhi.to_csv(
    "reports/hhi_concentration.csv",
    index=False
)

print(hhi.head())

print("\nSaved:")
print("reports/hhi_concentration.csv")