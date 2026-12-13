import os
import sqlite3
import json
import time

DB_PATH = "data/cache.db"

# Asegurar que existe la carpeta de datos
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Crea las tablas si no existen."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            key       TEXT PRIMARY KEY,
            data      TEXT NOT NULL,
            timestamp INTEGER NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS favorites (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            type      TEXT NOT NULL,   -- 'team' o 'player'
            item_id   INTEGER NOT NULL,
            name      TEXT NOT NULL,
            logo      TEXT
        )
    """)
    conn.commit()
    conn.close()

# ── Cache helpers ──────────────────────────────────────────────────────────────

CACHE_TTL = 60 * 60 * 6  # 6 horas

def cache_get(key: str):
    conn = get_db()
    row = conn.execute(
        "SELECT data, timestamp FROM cache WHERE key = ?", (key,)
    ).fetchone()
    conn.close()
    if row and (time.time() - row["timestamp"]) < CACHE_TTL:
        return json.loads(row["data"])
    return None

def cache_set(key: str, data):
    conn = get_db()
    conn.execute(
        "INSERT OR REPLACE INTO cache (key, data, timestamp) VALUES (?, ?, ?)",
        (key, json.dumps(data), int(time.time()))
    )
    conn.commit()
    conn.close()

# ── Favorites helpers ──────────────────────────────────────────────────────────

def add_favorite(type_: str, item_id: int, name: str, logo: str = None):
    conn = get_db()
    conn.execute(
        "INSERT OR IGNORE INTO favorites (type, item_id, name, logo) VALUES (?,?,?,?)",
        (type_, item_id, name, logo)
    )
    conn.commit()
    conn.close()

def get_favorites():
    conn = get_db()
    rows = conn.execute("SELECT * FROM favorites").fetchall()
    conn.close()
    return [dict(r) for r in rows]

def remove_favorite(fav_id: int):
    conn = get_db()
    conn.execute("DELETE FROM favorites WHERE id = ?", (fav_id,))
    conn.commit()
    conn.close()
