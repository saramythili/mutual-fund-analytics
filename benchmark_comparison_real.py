import pandas as pd
import matplotlib.pyplot as plt

bench = pd.read_csv(
    "data/processed/10_benchmark_indices.csv"
)

bench["date"] = pd.to_datetime(
    bench["date"]
)

plt.figure(figsize=(12,6))

for idx in bench["index_name"].unique():

    temp = bench[
        bench["index_name"] == idx
    ]

    plt.plot(
        temp["date"],
        temp["close_value"],
        label=idx
    )

plt.legend()

plt.title(
    "NIFTY50 vs NIFTY100"
)

plt.tight_layout()

plt.savefig(
    "reports/benchmark_comparison_real.png"
)

print(
    "Saved: reports/benchmark_comparison_real.png"
)