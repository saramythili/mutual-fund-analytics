import pandas as pd
from scipy.stats import linregress

funds = pd.read_csv(
    "data/processed/07_scheme_performance_clean.csv"
)

results = []

for _, row in funds.iterrows():

    alpha = row["alpha"]
    beta = row["beta"]

    results.append(
        [
            row["scheme_name"],
            alpha,
            beta
        ]
    )

out = pd.DataFrame(
    results,
    columns=[
        "scheme_name",
        "alpha",
        "beta"
    ]
)

out.to_csv(
    "reports/alpha_beta.csv",
    index=False
)

print("Saved: reports/alpha_beta.csv")