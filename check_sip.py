import pandas as pd

df = pd.read_csv(
    "data/processed/04_monthly_sip_inflows.csv"
)

print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())