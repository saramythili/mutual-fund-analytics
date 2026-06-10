import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv(
    "data/processed/06_industry_folio_count.csv"
)

# Convert month column
df["month"] = pd.to_datetime(df["month"])

plt.figure(figsize=(12,6))

plt.plot(
    df["month"],
    df["total_folios_crore"],
    marker="o"
)

plt.title("Mutual Fund Folio Growth (2022-2025)")
plt.xlabel("Month")
plt.ylabel("Total Folios (Crore)")

# Mark first point
plt.annotate(
    f"{df['total_folios_crore'].iloc[0]:.2f}",
    (df["month"].iloc[0], df["total_folios_crore"].iloc[0])
)

# Mark last point
plt.annotate(
    f"{df['total_folios_crore'].iloc[-1]:.2f}",
    (df["month"].iloc[-1], df["total_folios_crore"].iloc[-1])
)

plt.tight_layout()

plt.savefig(
    "reports/folio_growth.png"
)

plt.close()

print("Folio growth chart saved successfully")