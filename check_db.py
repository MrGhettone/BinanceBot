import sqlite3
import os

DB_PATH = os.getenv("DB_PATH")

print(f"trades {DB_PATH}")
conn = sqlite3.connect('bottrading.db')
# trades = conn.execute('SELECT DISTINCT * FROM trades ORDER BY timestamp DESC').fetchall()
trades = conn.execute('SELECT DISTINCT * FROM trades WHERE side NOT LIKE \'%SELL\' GROUP BY side HAVING MAX(timestamp) ORDER BY timestamp DESC').fetchall()
conn.close()


for trade in trades:
    print(trade)
