"""Application configuration settings."""

from pathlib import Path

# Base directory of the project (two levels up from this file: job_tracker/config/settings.py)
BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent

# Path to the SQLite database file
DB_PATH: Path = BASE_DIR / "jobs.db"
