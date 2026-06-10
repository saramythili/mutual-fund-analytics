import pandas as pd

df = pd.read_csv(
    "data/processed/02_nav_history_clean.csv"
)

print(df.columns.tolist())

print(df.head())