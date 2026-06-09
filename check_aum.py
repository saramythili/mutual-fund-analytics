import pandas as pd

df = pd.read_csv("data/processed/03_aum_by_fund_house.csv")

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())