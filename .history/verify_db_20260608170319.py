import sqlite3

conn = sqlite3.connect("mutual_funds.db")

tables = [
    "dim_fund",
    "fact_nav",
    "fact_performance",
    "fact_transactions",
    "fact_aum"
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(table, count)

conn.close()