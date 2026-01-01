import sqlite3

# Check if actors exist in the reconciliation database
db_path = "../lobapp-transformation/output_data/reconciliation.db"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check which actor tables exist
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE '%actor%' OR name LIKE '%senateur%' OR name LIKE '%depute%';")
tables = cursor.fetchall()
print("Tables with actor data:", [t[0] for t in tables])

# Try to find actors in various tables
for table in ['actor', 'an_acteur', 'senat_acteur']:
    try:
        cursor.execute(f"SELECT * FROM {table} LIMIT 3")
        rows = cursor.fetchall()
        if rows:
            print(f"\n{table}: Found {len(rows)} sample rows")
            cursor.execute(f"PRAGMA table_info({table})")
            cols = [col[1] for col in cursor.fetchall()]
            print(f"Columns: {cols}")
            for row in rows:
                print(row)
    except sqlite3.OperationalError as e:
        print(f"{table}: {e}")

conn.close()
