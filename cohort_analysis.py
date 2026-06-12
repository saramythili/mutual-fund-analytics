import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/08_investor_transactions_clean.csv"
)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

# First transaction year
first_txn = (
    df.groupby("investor_id")["transaction_date"]
    .min()
    .reset_index()
)

first_txn["cohort_year"] = (
    first_txn["transaction_date"]
    .dt.year
)

df = df.merge(
    first_txn[
        ["investor_id", "cohort_year"]
    ],
    on="investor_id"
)

cohort = (
    df.groupby("cohort_year")
    .agg(
        total_invested=("amount_inr", "sum"),
        avg_investment=("amount_inr", "mean"),
        investors=("investor_id", "nunique")
    )
    .reset_index()
)

cohort.to_csv(
    "reports/cohort_analysis.csv",
    index=False
)

print(cohort)

print("\nSaved:")
print("reports/cohort_analysis.csv")