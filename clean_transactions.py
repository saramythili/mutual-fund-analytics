import pandas as pd

print("Loading transactions...")

df = pd.read_csv(
    "data/processed/08_investor_transactions.csv"
)

# Date format
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

# Standardize transaction type
df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.upper()
)

# Keep only positive amounts
invalid_amounts = (df["amount_inr"] <= 0).sum()

print("Invalid Amount Records:", invalid_amounts)

df = df[df["amount_inr"] > 0]

# KYC validation
print("\nKYC Values:")
print(df["kyc_status"].unique())

# Save
df.to_csv(
    "data/processed/08_investor_transactions_clean.csv",
    index=False
)

print("Saved cleaned transactions")
print("Rows:", len(df))