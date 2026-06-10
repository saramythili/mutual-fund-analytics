import pandas as pd

df = pd.read_csv(
    "data/processed/08_investor_transactions_clean.csv"
)

print(df.columns.tolist())