import pandas as pd

df = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

risk = input(
    "Enter Risk Level (Low/Moderate/High): "
)

filtered = df[
    df["risk_grade"]
    .str.contains(
        risk,
        case=False,
        na=False
    )
]

top = (
    filtered
    .sort_values(
        "sharpe_ratio",
        ascending=False
    )
    .head(3)
)

print("\nRecommended Funds\n")

print(
    top[
        [
            "scheme_name",
            "risk_grade",
            "sharpe_ratio",
            "return_3yr_pct"
        ]
    ]
)