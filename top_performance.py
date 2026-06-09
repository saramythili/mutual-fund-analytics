import pandas as pd

performance = pd.read_csv(
    "data/processed/07_scheme_performance.csv"
)

print("\nTOP 10 FUNDS - 1 YEAR RETURN")
print("=" * 60)

top_1yr = performance.sort_values(
    by="return_1yr_pct",
    ascending=False
)[["scheme_name", "return_1yr_pct"]]

print(top_1yr.head(10))

print("\nTOP 10 FUNDS - 3 YEAR RETURN")
print("=" * 60)

top_3yr = performance.sort_values(
    by="return_3yr_pct",
    ascending=False
)[["scheme_name", "return_3yr_pct"]]

print(top_3yr.head(10))

print("\nTOP 10 FUNDS - 5 YEAR RETURN")
print("=" * 60)

top_5yr = performance.sort_values(
    by="return_5yr_pct",
    ascending=False
)[["scheme_name", "return_5yr_pct"]]

print(top_5yr.head(10))