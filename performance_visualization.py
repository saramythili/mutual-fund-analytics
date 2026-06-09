import pandas as pd
import matplotlib.pyplot as plt

performance = pd.read_csv(
    "data/processed/07_scheme_performance.csv"
)

top_10 = performance.sort_values(
    by="return_5yr_pct",
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

plt.bar(
    top_10["scheme_name"],
    top_10["return_5yr_pct"]
)

plt.xticks(rotation=90)

plt.title("Top 10 Funds by 5 Year Return")
plt.ylabel("5 Year Return (%)")

plt.tight_layout()

plt.savefig(
    "reports/top_10_funds_5yr_return.png"
)

print("Chart saved successfully")