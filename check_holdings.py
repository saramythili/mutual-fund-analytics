import pandas as pd

df = pd.read_csv(
    "data/processed/09_portfolio_holdings.csv"
)

print(df.columns.tolist())

print(df.head())