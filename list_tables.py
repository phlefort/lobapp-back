import sqlite3

conn = sqlite3.connect('../lobapp-transformation/output_data/reconciliation.db')
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = cursor.fetchall()

print(f"Total tables: {len(tables)}\n")
for table in tables:
    print(table[0])
    
conn.close()
