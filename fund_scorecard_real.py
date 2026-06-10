import pandas as pd

cagr = pd.read_csv("reports/real_cagr.csv")
sharpe = pd.read_csv("reports/real_sharpe.csv")
alpha = pd.read_csv("reports/alpha_beta_real.csv")
dd = pd.read_csv("reports/max_drawdown_real.csv")

df = cagr.merge(
    sharpe,
    on="amfi_code"
)

df = df.merge(
    alpha,
    on="amfi_code"
)

df = df.merge(
    dd,
    on="amfi_code"
)

df["cagr_rank"] = df["cagr"].rank(pct=True)
df["sharpe_rank"] = df["sharpe_ratio"].rank(pct=True)
df["alpha_rank"] = df["alpha"].rank(pct=True)

df["dd_rank"] = (
    -df["max_drawdown"]
).rank(pct=True)

df["score"] = (
    df["cagr_rank"]*30
    +
    df["sharpe_rank"]*25
    +
    df["alpha_rank"]*20
    +
    df["dd_rank"]*25
)

df = df.sort_values(
    "score",
    ascending=False
)

df.to_csv(
    "reports/fund_scorecard_real.csv",
    index=False
)

print(
    "Saved: reports/fund_scorecard_real.csv"
)