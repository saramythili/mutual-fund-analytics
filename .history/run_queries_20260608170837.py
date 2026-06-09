import sqlite3
import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

conn = sqlite3.connect("mutual_funds.db")

queries = {
    "top_5_funds_5yr_return": """
        SELECT scheme_name, return_5yr_pct
        FROM fact_performance
        ORDER BY return_5yr_pct DESC
        LIMIT 5
    """,

    "average_nav": """
        SELECT ROUND(AVG(nav),2) AS avg_nav
        FROM fact_nav
    """,

    "transactions_by_state": """
        SELECT state, COUNT(*) AS total_transactions
        FROM fact_transactions
        GROUP BY state
        ORDER BY total_transactions DESC
    """
}

for name, query in queries.items():

    df = pd.read_sql_query(query, conn)

    output_file = f"reports/{name}.csv"

    df.to_csv(output_file, index=False)

    print(f"Saved: {output_file}")

conn.close()

print("All query outputs saved successfully!")