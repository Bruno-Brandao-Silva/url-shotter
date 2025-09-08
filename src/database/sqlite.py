import sqlite3
import os


def get_db_connection():
    conn = sqlite3.connect("data/database.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    schema_path = os.path.join(os.path.dirname(__file__), "..", "schema", "sqlite.sql")
    with open(schema_path) as f:
        try:
            conn.executescript(f.read())
        except sqlite3.OperationalError as e:
            if "already exists" not in str(e):
                raise
    conn.close()
