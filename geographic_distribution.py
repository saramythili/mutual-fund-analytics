import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/08_investor_transactions_clean.csv"
)

# -----------------------------------
# SIP Amount by State
# -----------------------------------

state_amount = (
    df.groupby("state")["amount_inr"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))

state_amount.plot(kind="barh")

plt.title("Top 10 States by Investment Amount")
plt.xlabel("Investment Amount (INR)")

plt.tight_layout()

plt.savefig(
    "reports/state_distribution.png"
)

plt.close()

# -----------------------------------
# T30 vs B30
# -----------------------------------

city_tier = (
    df["city_tier"]
    .value_counts()
)

plt.figure(figsize=(6,6))

plt.pie(
    city_tier,
    labels=city_tier.index,
    autopct="%1.1f%%"
)

plt.title("T30 vs B30 Distribution")

plt.savefig(
    "reports/t30_b30_distribution.png"
)

plt.close()

print("Geographic charts saved successfully")