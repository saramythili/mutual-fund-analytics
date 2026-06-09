import pandas as pd

performance = pd.read_csv(
    "data/processed/07_scheme_performance.csv"
)

print("\n" + "=" * 60)
print("SCHEME PERFORMANCE ANALYSIS")
print("=" * 60)

print("\nShape:")
print(performance.shape)

print("\nColumns:")
print(performance.columns.tolist())

print("\nFirst 5 Rows:")
print(performance.head())