import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

os.makedirs("reports", exist_ok=True)

df = pd.read_csv("data/processed/05_category_inflows.csv")

pivot = df.pivot_table(
    index="category",
    columns="month",
    values="net_inflow_crore",
    aggfunc="sum"
)

plt.figure(figsize=(14,8))

sns.heatmap(
    pivot,
    cmap="YlGnBu"
)

plt.title("Category Inflow Heatmap")

plt.tight_layout()

plt.savefig("reports/category_heatmap.png")

print("Saved: reports/category_heatmap.png")