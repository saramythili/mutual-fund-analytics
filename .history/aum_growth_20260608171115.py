import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

aum = pd.read_csv("data/processed/03_aum_by_fund_house.csv")

aum["date"] = pd.to_datetime(aum["date"])
aum["year"] = aum["date"].dt.year

plt.figure(figsize=(14, 7))

sns.barplot(
    data=aum,
    x="year",
    y="aum_crore",
    hue="fund_house"
)

plt.title("AUM Growth by Fund House (2022-2025)")
plt.ylabel("AUM (Crore)")
plt.tight_layout()

plt.savefig("reports/aum_growth.png")

print("Saved: reports/aum_growth.png")