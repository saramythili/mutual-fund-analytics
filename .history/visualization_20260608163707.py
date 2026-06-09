import pandas as pd
import matplotlib.pyplot as plt
import os

print("Loading data...")

fund_master = pd.read_csv("data/processed/01_fund_master.csv")

top_funds = fund_master["fund_house"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_funds.plot(kind="bar")

plt.title("Top 10 Fund Houses by Number of Schemes")
plt.xlabel("Fund House")
plt.ylabel("Scheme Count")

plt.tight_layout()

os.makedirs("reports", exist_ok=True)

plt.savefig("reports/top_fund_houses.png")

print("Chart saved successfully in reports folder")

plt.show()