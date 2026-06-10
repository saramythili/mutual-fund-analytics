import pandas as pd
import numpy as np

perf = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

perf["cagr_1yr"] = perf["return_1yr_pct"] / 100
perf["cagr_3yr"] = perf["return_3yr_pct"] / 100
perf["cagr_5yr"] = perf["return_5yr_pct"] / 100

result = perf[
    [
        "scheme_name",
        "cagr_1yr",
        "cagr_3yr",
        "cagr_5yr"
    ]
]

result.to_csv(
    "reports/cagr_comparison.csv",
    index=False
)

print("Saved: reports/cagr_comparison.csv")