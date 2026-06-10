import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/08_investor_transactions_clean.csv"
)

# -------------------------
# Age Group Pie Chart
# -------------------------

age_counts = df["age_group"].value_counts()

plt.figure(figsize=(8,8))
plt.pie(
    age_counts,
    labels=age_counts.index,
    autopct="%1.1f%%"
)

plt.title("Investor Age Group Distribution")

plt.savefig(
    "reports/age_group_distribution.png"
)

plt.close()

# -------------------------
# Gender Split Pie Chart
# -------------------------

gender_counts = df["gender"].value_counts()

plt.figure(figsize=(8,8))

plt.pie(
    gender_counts,
    labels=gender_counts.index,
    autopct="%1.1f%%"
)

plt.title("Gender Distribution")

plt.savefig(
    "reports/gender_distribution.png"
)

plt.close()

print("Charts saved successfully")