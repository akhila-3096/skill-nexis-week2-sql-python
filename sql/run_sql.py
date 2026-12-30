"""
Skill Nexis Week 2 - SQL runner
Builds a SQLite database from the CSV files in ../data, runs every query in
week2_sql_queries.sql, prints the results and saves them to sql_results.txt.

Run:  python sql/run_sql.py     (from the project folder)
"""
import sqlite3
from pathlib import Path

import pandas as pd

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data"
SQL_FILE = PROJECT / "sql" / "week2_sql_queries.sql"
RESULTS_FILE = PROJECT / "sql" / "sql_results.txt"
DB_FILE = PROJECT / "outputs" / "global_superstore.db"


def build_database() -> sqlite3.Connection:
    """Load the three CSV files into SQLite tables: orders, returns, people."""
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    if DB_FILE.exists():
        DB_FILE.unlink()
    conn = sqlite3.connect(DB_FILE)
    tables = {
        "orders": DATA / "global_superstore_orders.csv",
        "returns": DATA / "returns.csv",
        "people": DATA / "people.csv",
    }
    for table, csv_path in tables.items():
        df = pd.read_csv(csv_path)
        df.to_sql(table, conn, index=False)
        print(f"Loaded table '{table}': {len(df):,} rows, {len(df.columns)} columns")
    return conn


def split_queries(sql_text: str):
    """Split the .sql file into (title, query) pairs using the comment headers."""
    queries = []
    title_lines, buffer = [], []
    for line in sql_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("-- Q"):
            title_lines = [stripped.lstrip("- ").strip()]
        elif title_lines and stripped.startswith("--") and set(stripped) != {"-"}:
            title_lines.append(stripped.lstrip("- ").strip())
        elif stripped.startswith("--"):
            continue
        elif stripped:
            buffer.append(line)
            if stripped.endswith(";"):
                queries.append((" ".join(title_lines), "\n".join(buffer)))
                title_lines, buffer = [], []
    return queries


def main() -> None:
    conn = build_database()
    queries = split_queries(SQL_FILE.read_text())
    print(f"\nRunning {len(queries)} queries from {SQL_FILE.name}\n")

    out_lines = [
        "Skill Nexis Week 2 - SQL for Data Analysis: Query Results",
        "Dataset: Global Superstore (orders / returns / people)",
        "=" * 78,
    ]
    for title, query in queries:
        result = pd.read_sql_query(query, conn)
        block = ["", title, "-" * 78, result.to_string(index=False)]
        print("\n".join(block))
        out_lines.extend(block)

    RESULTS_FILE.write_text("\n".join(out_lines) + "\n")
    conn.close()
    print(f"\nAll {len(queries)} queries ran successfully.")
    print(f"Results saved to {RESULTS_FILE}")
    print(f"Database saved to {DB_FILE}")


if __name__ == "__main__":
    main()
