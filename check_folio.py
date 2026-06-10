import pandas as pd

df = pd.read_csv(
    "data/processed/06_industry_folio_count.csv"
)

print(df.columns.tolist())

print(df.head())