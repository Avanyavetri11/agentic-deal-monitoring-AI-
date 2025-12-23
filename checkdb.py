import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), "watchdog.db")

conn = sqlite3.connect(DB)
c = conn.cursor()

# Force old price to be higher
c.execute("""
UPDATE state
SET price = 300000
WHERE url LIKE '%iphone%'
""")

conn.commit()
conn.close()

print("DB price manually increased for testing")
