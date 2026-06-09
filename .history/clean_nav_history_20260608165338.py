import pandas as pd

print("Loading NAV history...")

df = pd.read_csv("data/processed/02_nav_history.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Sort
df = df.sort_values(
    ["amfi_code", "date"]
)

# Remove duplicates
before = len(df)

df = df.drop_duplicates()

after = len(df)

print(f"Duplicates Removed: {before - after}")

# Forward fill NAV within each fund
df["nav"] = df.groupby(
    "amfi_code"
)["nav"].ffill()

# Remove invalid NAV values
invalid_nav = (df["nav"] <= 0).sum()

print(f"Invalid NAV Records: {invalid_nav}")

df = df[df["nav"] > 0]

# Save
df.to_csv(
    "data/processed/02_nav_history_clean.csv",
    index=False
)

print("Saved cleaned NAV history")
print("Rows:", len(df))