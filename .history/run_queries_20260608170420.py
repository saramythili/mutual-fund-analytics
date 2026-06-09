import sqlite3
import pandas as pd

conn = sqlite3.connect("mutual_funds.db")

queries = {
    "Top 5 Funds by 5Y Return": """
        SELECT scheme_name, return_5yr_pct
        FROM fact_performance
        ORDER BY return_5yr_pct DESC
        LIMIT 5
    """,

    "Average NAV": """
        SELECT ROUND(AVG(nav),2) AS avg_nav
        FROM fact_nav
    """,

    "Transactions by State": """
        SELECT state, COUNT(*) AS total_transactions
        FROM fact_transactions
        GROUP BY state
        ORDER BY total_transactions DESC
        LIMIT 10
    """
}

for title, query in queries.items():
    print("\n" + "="*60)
    print(title)
    print("="*60)

    df = pd.read_sql_query(query, conn)
    print(df)

conn.close()