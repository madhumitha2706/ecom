from flask import Flask, jsonify, request, abort
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB = Path(__file__).parent / "ecommerce.db"

@app.route('/')
def home():
    return '''
    <h2>✅ E-commerce Inventory API is running!</h2>
    <ul>
        <li><a href="/products">/products</a></li>
        <li><a href="/customers">/customers</a></li>
        <li><a href="/low-stock">/low-stock</a></li>
        <li><a href="/reports/fast-selling?n=5">/reports/fast-selling?n=5</a></li>
    </ul>
    '''

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/products')
def products():
    conn = get_db()
    data = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return jsonify([dict(x) for x in data])

@app.route('/customers')
def customers():
    conn = get_db()
    data = conn.execute('SELECT * FROM customers').fetchall()
    conn.close()
    return jsonify([dict(x) for x in data])

@app.route('/low-stock')
def low_stock():
    conn = get_db()
    data = conn.execute('SELECT * FROM view_low_stock_products').fetchall()
    conn.close()
    return jsonify([dict(x) for x in data])

@app.route('/reports/fast-selling')
def fast_selling():
    n = int(request.args.get('n', 5))
    conn = get_db()
    data = conn.execute('''
        SELECT p.id, p.name, SUM(oi.quantity) AS total_sold
        FROM order_items oi
        JOIN products p ON p.id = oi.product_id
        GROUP BY p.id, p.name
        ORDER BY total_sold DESC
        LIMIT ?
    ''', (n,)).fetchall()
    conn.close()
    return jsonify([dict(x) for x in data])

if __name__ == '__main__':
    app.run(debug=True)
