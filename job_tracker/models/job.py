"""Data model for a job application."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Job:
    """Represents a single job application record."""

    company_name: str
    job_title: str
    location: str
    job_description: str
    application_date: str
    status: str = "Applied"
    notes: str = ""
    id: Optional[int] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
