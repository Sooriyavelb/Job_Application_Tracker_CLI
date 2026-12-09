"""SQLite database connection and schema initialization."""

import sqlite3
from pathlib import Path
from job_tracker.config.settings import DB_PATH


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Create and return a connection to the SQLite database."""
    conn = sqlite3.connect(db_path)
    # Return rows as dictionary-like objects (sqlite3.Row) instead of plain tuples
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: Path = DB_PATH) -> None:
    """Create the jobs table if it does not already exist."""
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_name TEXT NOT NULL,
        job_title TEXT NOT NULL,
        location TEXT NOT NULL,
        job_description TEXT NOT NULL,
        application_date TEXT NOT NULL,
        status TEXT NOT NULL,
        notes TEXT DEFAULT '',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    );
    """
    # Using 'with' automatically commits changes and closes the connection safely
    with get_connection(db_path) as conn:
        conn.execute(create_table_sql)
        conn.commit()
