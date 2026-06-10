import pandas as pd
import numpy as np

funds = pd.read_csv("reports/real_daily_returns.csv")

bench = pd.read_csv(
    "data/processed/10_benchmark_indices.csv"
)

funds["date"] = pd.to_datetime(funds["date"])
bench["date"] = pd.to_datetime(bench["date"])

nifty = bench[
    bench["index_name"] == "NIFTY100"
].copy()

nifty["benchmark_return"] = (
    nifty["close_value"]
    .pct_change()
)

results = []

for fund in funds["amfi_code"].dropna().unique():

    temp = funds[
        funds["amfi_code"] == fund
    ]

    merged = pd.merge(
        temp,
        nifty[
            ["date", "benchmark_return"]
        ],
        on="date"
    )

    merged = merged.dropna()

    if len(merged) < 50:
        continue

    tracking_error = (
        (
            merged["daily_return"]
            -
            merged["benchmark_return"]
        ).std()
    ) * np.sqrt(252)

    results.append(
        [fund, tracking_error]
    )

out = pd.DataFrame(
    results,
    columns=[
        "amfi_code",
        "tracking_error"
    ]
)

out.to_csv(
    "reports/tracking_error.csv",
    index=False
)

print("Saved: reports/tracking_error.csv")