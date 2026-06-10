import pandas as pd

df = pd.read_csv(
    "data/processed/10_benchmark_indices.csv"
)

print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())