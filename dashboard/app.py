from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)
DB_PATH = '../bottrading.db'

@app.route('/')
def index():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    trades = conn.execute('SELECT * FROM trades ORDER BY timestamp DESC').fetchall()
    conn.close()
    return render_template('index.html', trades=trades)

@app.route('/delete/<int:trade_id>', methods=['POST'])
def delete_trade(trade_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM trades WHERE id = ?", (trade_id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)