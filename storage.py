import sqlite3,json
from pathlib import Path
DB=Path(__file__).with_name('procurement.db')
def connect():
    c=sqlite3.connect(DB); c.execute('CREATE TABLE IF NOT EXISTS records (id INTEGER PRIMARY KEY, kind TEXT NOT NULL, payload TEXT NOT NULL)'); return c
def save(kind,data):
    with connect() as c: c.execute('INSERT INTO records(kind,payload) VALUES (?,?)',(kind,json.dumps(data)))
def load(kind):
    with connect() as c: return [dict(json.loads(p),id=i) for i,p in c.execute('SELECT id,payload FROM records WHERE kind=? ORDER BY id DESC',(kind,))]
