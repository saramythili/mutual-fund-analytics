import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/08_investor_transactions_clean.csv"
)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

sip = df[
    df["transaction_type"] == "SIP"
].copy()

sip = sip.sort_values(
    ["investor_id", "transaction_date"]
)

results = []

for investor, group in sip.groupby("investor_id"):

    if len(group) < 6:
        continue

    gaps = (
        group["transaction_date"]
        .diff()
        .dt.days
        .dropna()
    )

    avg_gap = gaps.mean()

    status = (
        "At Risk"
        if avg_gap > 35
        else "Healthy"
    )

    results.append([
        investor,
        round(avg_gap, 2),
        status
    ])

report = pd.DataFrame(
    results,
    columns=[
        "investor_id",
        "avg_gap_days",
        "status"
    ]
)

report.to_csv(
    "reports/sip_continuity_report.csv",
    index=False
)

print(report.head())

print("\nSaved:")
print("reports/sip_continuity_report.csv")