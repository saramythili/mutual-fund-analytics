import pandas as pd

perf = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

result = perf[
    [
        "scheme_name",
        "max_drawdown_pct"
    ]
]

result.to_csv(
    "reports/max_drawdown.csv",
    index=False
)

print("Saved: reports/max_drawdown.csv")