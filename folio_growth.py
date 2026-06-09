import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/processed/06_industry_folio_count.csv")

df["date"] = pd.to_datetime(df["date"])

plt.figure(figsize=(12,6))

plt.plot(
    df["date"],
    df["folio_count_crore"]
)

plt.title("Industry Folio Growth")
plt.ylabel("Folio Count (Crore)")

plt.tight_layout()

plt.savefig("reports/folio_growth.png")

print("Saved: reports/folio_growth.png")