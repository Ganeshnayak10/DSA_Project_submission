import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "campusfind.db"

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, category TEXT NOT NULL, description TEXT NOT NULL,
            location TEXT NOT NULL, date TEXT NOT NULL,
            report_type TEXT NOT NULL CHECK(report_type IN ('lost','found')),
            status TEXT NOT NULL DEFAULT 'active')""")
        conn.execute("""CREATE TABLE IF NOT EXISTS claims (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id INTEGER NOT NULL, claimant TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending',
            submitted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")

def get_items():
    init_db()
    with connect() as c:
        return [dict(r) for r in c.execute("SELECT * FROM items WHERE status != 'deleted' ORDER BY id DESC")]

def get_item(item_id):
    with connect() as c:
        row = c.execute("SELECT * FROM items WHERE id=?", (item_id,)).fetchone()
        return dict(row) if row else None

def add_item(data):
    with connect() as c:
        cur = c.execute("""INSERT INTO items(name,category,description,location,date,report_type)
            VALUES(?,?,?,?,?,?)""", tuple(data[k] for k in ("name","category","description","location","date","report_type")))
        return cur.lastrowid

def update_item(item_id, data):
    with connect() as c:
        c.execute("""UPDATE items SET name=?,category=?,description=?,location=?,date=?,report_type=?
            WHERE id=?""", tuple(data[k] for k in ("name","category","description","location","date","report_type")) + (item_id,))

def update_item_status(item_id, status):
    with connect() as c:
        c.execute("UPDATE items SET status=? WHERE id=?", (status, item_id))

def delete_item(item_id):
    with connect() as c:
        c.execute("UPDATE items SET status='deleted' WHERE id=?", (item_id,))

def restore_item(item):
    with connect() as c:
        c.execute("UPDATE items SET status=? WHERE id=?", (item.get("status","active"), item["id"]))

def add_claim(item_id, claimant):
    with connect() as c:
        c.execute("INSERT INTO claims(item_id,claimant) VALUES(?,?)", (item_id, claimant))

def get_claims(status=None):
    with connect() as c:
        if status:
            rows = c.execute("SELECT * FROM claims WHERE status=? ORDER BY id", (status,))
        else:
            rows = c.execute("SELECT * FROM claims ORDER BY id")
        return [dict(r) for r in rows]

def update_claim(claim_id, status):
    with connect() as c:
        c.execute("UPDATE claims SET status=? WHERE id=?", (status, claim_id))
