import pandas as pd
import numpy as np

perf = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

RF = 0.065

perf["sharpe_calc"] = (
    (perf["return_3yr_pct"]/100 - RF)
    /
    (perf["std_dev_ann_pct"]/100)
)

perf = perf.sort_values(
    "sharpe_calc",
    ascending=False
)

perf[
    [
        "scheme_name",
        "sharpe_calc"
    ]
].to_csv(
    "reports/sharpe_rankings.csv",
    index=False
)

print("Saved: reports/sharpe_rankings.csv")