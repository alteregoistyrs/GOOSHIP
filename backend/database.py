import os, sqlite3
from flask import g
PATH = os.environ.get("DB_PATH", os.path.join(os.path.dirname(__file__), "gooship.db"))

def db():
    if "db" not in g:
        g.db = sqlite3.connect(PATH)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    c = g.pop("db", None)
    if c: c.close()

def init_db():
    c = sqlite3.connect(PATH)
    c.executescript("""
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT UNIQUE, avatar TEXT DEFAULT '🥷',
      bio TEXT DEFAULT '', pw TEXT, token TEXT UNIQUE, xp INTEGER DEFAULT 0);
    CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY, uid INTEGER, text TEXT, likes INTEGER DEFAULT 0,
      ts DATETIME DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS likes(uid INTEGER, pid INTEGER, PRIMARY KEY(uid,pid));
    CREATE TABLE IF NOT EXISTS friends(a INTEGER, b INTEGER, status TEXT, PRIMARY KEY(a,b));
    CREATE TABLE IF NOT EXISTS challenges(id INTEGER PRIMARY KEY, frm INTEGER, too INTEGER, quiz TEXT,
      s_frm INTEGER, s_to INTEGER, status TEXT DEFAULT 'open');
    """)
    c.commit(); c.close()
