import pandas as pd

nav = pd.read_csv(
    "data/processed/02_nav_history_clean.csv"
)

nav["date"] = pd.to_datetime(nav["date"])

results = []

for fund in nav["amfi_code"].unique():

    temp = nav[
        nav["amfi_code"] == fund
    ].sort_values("date")

    running_max = temp["nav"].cummax()

    drawdown = (
        temp["nav"] / running_max
    ) - 1

    max_dd = drawdown.min()

    worst_date = temp.loc[
        drawdown.idxmin(),
        "date"
    ]

    results.append(
        [fund, max_dd, worst_date]
    )

out = pd.DataFrame(
    results,
    columns=[
        "amfi_code",
        "max_drawdown",
        "worst_date"
    ]
)

out.to_csv(
    "reports/max_drawdown_real.csv",
    index=False
)

print(
    "Saved: reports/max_drawdown_real.csv"
)