import pandas as pd
from scipy.stats import linregress

# Fund returns
funds = pd.read_csv("reports/real_daily_returns.csv")

# Benchmark data
bench = pd.read_csv("data/processed/10_benchmark_indices.csv")

funds["date"] = pd.to_datetime(funds["date"])
bench["date"] = pd.to_datetime(bench["date"])

# NIFTY100 only
nifty = bench[bench["index_name"] == "NIFTY100"].copy()

nifty = nifty.sort_values("date")
nifty["benchmark_return"] = nifty["close_value"].pct_change()

results = []

for fund in funds["amfi_code"].dropna().unique():

    temp = funds[funds["amfi_code"] == fund].copy()

    merged = pd.merge(
        temp,
        nifty[["date", "benchmark_return"]],
        on="date",
        how="inner"
    )

    merged = merged.dropna()

    if len(merged) < 50:
        continue

    slope, intercept, r_value, p_value, std_err = linregress(
        merged["benchmark_return"],
        merged["daily_return"]
    )

    alpha = intercept * 252
    beta = slope

    results.append(
        [fund, alpha, beta]
    )

out = pd.DataFrame(
    results,
    columns=["amfi_code", "alpha", "beta"]
)

out.to_csv(
    "reports/alpha_beta_real.csv",
    index=False
)

print("Saved: reports/alpha_beta_real.csv")