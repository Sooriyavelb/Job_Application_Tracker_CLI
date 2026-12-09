"""Service layer containing business logic and validation for job applications."""

from datetime import datetime
from typing import Dict, List, Optional

from job_tracker.models.job import Job
from job_tracker.repositories.job_repository import JobRepository

# Allowed application statuses
VALID_STATUSES = ("Applied", "Interview", "Rejected", "Selected")


class JobService:
    """Handles validation, business rules, filtering, and statistics for jobs."""

    def __init__(self, repository: JobRepository) -> None:
        """Initialize the service with a JobRepository instance."""
        self.repository = repository

    def _validate_non_empty(self, value: str, field_name: str) -> str:
        """Ensure a required text field is not empty or only whitespace."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"{field_name} cannot be empty.")
        return cleaned

    def _validate_status(self, status: str) -> str:
        """Ensure the status is one of the allowed values (case-insensitive)."""
        normalized = status.strip().title()
        if normalized not in VALID_STATUSES:
            allowed = ", ".join(VALID_STATUSES)
            raise ValueError(f"Invalid status '{status}'. Must be one of: {allowed}")
        return normalized

    def _validate_date(self, date_str: str) -> str:
        """Ensure the application date is in YYYY-MM-DD format."""
        cleaned = date_str.strip()
        try:
            datetime.strptime(cleaned, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError(
                f"Invalid date '{date_str}'. Expected format: YYYY-MM-DD."
            ) from exc
        return cleaned

    def create_job(
        self,
        company_name: str,
        job_title: str,
        location: str,
        job_description: str,
        application_date: str,
        status: str = "Applied",
        notes: str = "",
    ) -> Job:
        """Validate inputs, create a Job object, and save it via the repository."""
        job = Job(
            company_name=self._validate_non_empty(company_name, "Company name"),
            job_title=self._validate_non_empty(job_title, "Job title"),
            location=self._validate_non_empty(location, "Location"),
            job_description=self._validate_non_empty(job_description, "Job description"),
            application_date=self._validate_date(application_date),
            status=self._validate_status(status),
            notes=notes.strip(),
        )
        return self.repository.add(job)

    def get_all_jobs(self) -> List[Job]:
        """Return all job applications."""
        return self.repository.get_all()

    def get_job_by_id(self, job_id: int) -> Optional[Job]:
        """Return a single job application by ID, or None if not found."""
        return self.repository.get_by_id(job_id)

    def update_job_status(self, job_id: int, new_status: str) -> bool:
        """Validate the new status and update the job in the repository."""
        validated_status = self._validate_status(new_status)
        return self.repository.update_status(job_id, validated_status)

    def delete_job(self, job_id: int) -> bool:
        """Delete a job application by ID."""
        return self.repository.delete(job_id)

    def filter_by_status(self, status: str) -> List[Job]:
        """Return all jobs matching a validated status."""
        validated_status = self._validate_status(status)
        all_jobs = self.repository.get_all()
        return [job for job in all_jobs if job.status == validated_status]

    def search_jobs(self, keyword: str) -> List[Job]:
        """Search jobs by keyword in company name, job title, location, or notes."""
        cleaned = self._validate_non_empty(keyword, "Search keyword").lower()
        all_jobs = self.repository.get_all()
        return [
            job
            for job in all_jobs
            if cleaned in job.company_name.lower()
            or cleaned in job.job_title.lower()
            or cleaned in job.location.lower()
            or cleaned in job.notes.lower()
        ]

    def get_statistics(self) -> Dict[str, int]:
        """Return total job count and counts grouped by each valid status."""
        all_jobs = self.repository.get_all()
        stats: Dict[str, int] = {"Total": len(all_jobs)}
        for status in VALID_STATUSES:
            stats[status] = sum(1 for job in all_jobs if job.status == status)
        return stats
