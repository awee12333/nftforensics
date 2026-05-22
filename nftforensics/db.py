import sqlite3
from .config import DB_PATH

def get_db(path: str | None = None) -> sqlite3.Connection:
    conn = sqlite3.connect(path or DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    _init_tables(conn)
    return conn

def _init_tables(conn: sqlite3.Connection):
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS reports (
        run_id TEXT PRIMARY KEY,
        target TEXT NOT NULL,
        target_type TEXT DEFAULT 'collection',
        suspicion_level TEXT DEFAULT 'clean',
        wash_trade_percentage REAL DEFAULT 0,
        summary TEXT DEFAULT '',
        timestamp TEXT DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS token_usage (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        run_id TEXT NOT NULL,
        agent_name TEXT NOT NULL,
        prompt_tokens INTEGER DEFAULT 0,
        completion_tokens INTEGER DEFAULT 0,
        total_tokens INTEGER DEFAULT 0,
        model TEXT DEFAULT '',
        timestamp TEXT DEFAULT (datetime('now'))
    );
    """)
    conn.commit()
