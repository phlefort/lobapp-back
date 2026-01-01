import sqlite3
import os

db_path = "../lobapp-transformation/output_data/reconciliation.db"
con = sqlite3.connect(db_path)
cur = con.cursor()

# Get all table names
tables = cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
table_names = [t[0] for t in tables]
print(f"Tables found: {table_names}")

# Details for relevant tables
targets = ['legislative_file', 'amendment', 'question', 'acteur', 'senat_senateur', 'depute']
for t in table_names:
    # simple fuzzy match
    if any(target in t.lower() for target in targets) or 'question' in t.lower() or 'amend' in t.lower():
        print(f"\n--- Schema for {t} ---")
        schema = cur.execute(f"SELECT sql FROM sqlite_master WHERE name='{t}'").fetchone()[0]
        print(schema)
