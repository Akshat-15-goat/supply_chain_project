"""
Runs every .sql file in sql/ against data/supply_chain.db and writes the
results to results/ as CSVs (for import into Power BI).

Usage:
    python scripts/02_run_queries.py
"""
import sqlite3
import pandas as pd
import glob
import os

DB_PATH = "data/supply_chain.db"
SQL_DIR = "sql"
RESULTS_DIR = "results"


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)

    for path in sorted(glob.glob(f"{SQL_DIR}/*.sql")):
        name = os.path.splitext(os.path.basename(path))[0]
        sql = open(path).read()
        result = pd.read_sql_query(sql, conn)
        out_path = f"{RESULTS_DIR}/{name}.csv"
        result.to_csv(out_path, index=False)
        print(f"=== {name} ===")
        print(result.to_string(index=False))
        print(f"-> saved to {out_path}\n")

    conn.close()


if __name__ == "__main__":
    main()
