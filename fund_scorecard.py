import pandas as pd

df = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

df["return_rank"] = (
    df["return_3yr_pct"]
    .rank(pct=True)
)

df["sharpe_rank"] = (
    df["sharpe_ratio"]
    .rank(pct=True)
)

df["alpha_rank"] = (
    df["alpha"]
    .rank(pct=True)
)

df["expense_rank"] = (
    (-df["expense_ratio_pct"])
    .rank(pct=True)
)

df["drawdown_rank"] = (
    (-df["max_drawdown_pct"])
    .rank(pct=True)
)

df["score"] = (
    df["return_rank"]*30
    +
    df["sharpe_rank"]*25
    +
    df["alpha_rank"]*20
    +
    df["expense_rank"]*15
    +
    df["drawdown_rank"]*10
)

df = df.sort_values(
    "score",
    ascending=False
)

df[
    [
        "scheme_name",
        "score"
    ]
].to_csv(
    "reports/fund_scorecard.csv",
    index=False
)

print("Saved: reports/fund_scorecard.csv")