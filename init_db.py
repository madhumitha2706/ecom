import sqlite3
from pathlib import Path

DB = Path(__file__).parent / "ecommerce.db"

def init_db():
    if DB.exists():
        DB.unlink()
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    with open("models.sql") as f:
        cur.executescript(f.read())
    cur.executemany("INSERT INTO categories(name) VALUES(?)",[("Electronics",),("Books",),("Clothing",)])
    cur.executemany("INSERT INTO products(name,category_id,price,stock) VALUES(?,?,?,?)",[
        ("Mouse",1,19.99,50),("Keyboard",1,49.99,30),("T-Shirt",3,10.0,100),("Novel",2,9.99,5)
    ])
    cur.executemany("INSERT INTO customers(name,email) VALUES(?,?)",[("Alice","alice@example.com"),("Bob","bob@example.com")])
    cur.execute("INSERT INTO orders(customer_id,total_amount) VALUES(?,?)",(1,0))
    oid = cur.lastrowid
    cur.executemany("INSERT INTO order_items(order_id,product_id,quantity,unit_price) VALUES(?,?,?,?)",[(oid,1,2,19.99),(oid,2,1,49.99)])
    cur.execute("UPDATE orders SET total_amount=(SELECT SUM(quantity*unit_price) FROM order_items WHERE order_id=?) WHERE id=?",(oid,oid))
    conn.commit()
    conn.close()
    print("Database initialized.")

if __name__ == "__main__":
    init_db()
