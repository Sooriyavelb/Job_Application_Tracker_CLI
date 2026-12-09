"""Repository layer for CRUD operations on job applications."""

from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import List, Optional

from job_tracker.config.settings import DB_PATH
from job_tracker.database.db import get_connection
from job_tracker.models.job import Job


class JobRepository:
    """Handles all SQLite database operations for Job records."""

    def __init__(self, db_path: Path = DB_PATH) -> None:
        """Initialize the repository with a database path."""
        self.db_path = db_path

    def _row_to_job(self, row: sqlite3.Row) -> Job:
        """Convert a SQLite database row into a Job dataclass object."""
        return Job(
            id=row["id"],
            company_name=row["company_name"],
            job_title=row["job_title"],
            location=row["location"],
            job_description=row["job_description"],
            application_date=row["application_date"],
            status=row["status"],
            notes=row["notes"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def add(self, job: Job) -> Job:
        """Insert a new job application into the database and return it with its new ID."""
        now = datetime.now(timezone.utc).isoformat()
        insert_sql = """
        INSERT INTO jobs (
            company_name, job_title, location, job_description,
            application_date, status, notes, created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
        """
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(
                insert_sql,
                (
                    job.company_name,
                    job.job_title,
                    job.location,
                    job.job_description,
                    job.application_date,
                    job.status,
                    job.notes,
                    now,
                    now,
                ),
            )
            conn.commit()
            job.id = cursor.lastrowid
            job.created_at = now
            job.updated_at = now
        return job

    def get_all(self) -> List[Job]:
        """Return all job applications ordered by newest first."""
        select_sql = "SELECT * FROM jobs ORDER BY id DESC;"
        with get_connection(self.db_path) as conn:
            rows = conn.execute(select_sql).fetchall()
        return [self._row_to_job(row) for row in rows]

    def get_by_id(self, job_id: int) -> Optional[Job]:
        """Return a single job application by ID, or None if not found."""
        select_sql = "SELECT * FROM jobs WHERE id = ?;"
        with get_connection(self.db_path) as conn:
            row = conn.execute(select_sql, (job_id,)).fetchone()
        if row is None:
            return None
        return self._row_to_job(row)

    def update_status(self, job_id: int, new_status: str) -> bool:
        """Update the status of a job application. Returns True if a row was updated."""
        now = datetime.now(timezone.utc).isoformat()
        update_sql = """
        UPDATE jobs
        SET status = ?, updated_at = ?
        WHERE id = ?;
        """
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(update_sql, (new_status, now, job_id))
            conn.commit()
            return cursor.rowcount > 0

    def delete(self, job_id: int) -> bool:
        """Delete a job application by ID. Returns True if a row was deleted."""
        delete_sql = "DELETE FROM jobs WHERE id = ?;"
        with get_connection(self.db_path) as conn:
            cursor = conn.execute(delete_sql, (job_id,))
            conn.commit()
            return cursor.rowcount > 0
