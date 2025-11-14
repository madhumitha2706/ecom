import sqlite3, argparse
from pathlib import Path

DB = Path(__file__).parent / "ecommerce.db"

def report(year, month):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("""
        SELECT COUNT(DISTINCT o.id), SUM(o.total_amount), SUM(oi.quantity)
        FROM orders o JOIN order_items oi ON o.id=oi.order_id
        WHERE strftime('%Y',o.order_date)=? AND strftime('%m',o.order_date)=?
    """, (f"{year:04d}", f"{month:02d}"))
    row = cur.fetchone()
    conn.close()
    print({"year":year,"month":month,"orders":row[0] or 0,"revenue":row[1] or 0,"items_sold":row[2] or 0})

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--year",type=int,required=True)
    p.add_argument("--month",type=int,required=True)
    a=p.parse_args()
    report(a.year,a.month)
