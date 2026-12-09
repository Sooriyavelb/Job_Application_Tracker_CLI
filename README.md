# Job Application Tracker CLI

A modular Python command-line application to track job applications using SQLite.

## Features

- Add, view, update, and delete job applications
- Search and filter applications by status (`Applied`, `Interview`, `Rejected`, `Selected`)
- Export applications to CSV
- View application statistics

## Tech Stack

- **Python 3.13+**
- **SQLite** (`sqlite3`)
- **argparse** (CLI)
- **pytest** (Testing)

## Project Structure

```text
Job Application Tracker CLI/
├── job_tracker/
│   ├── config/          # App settings and database path
│   ├── database/        # SQLite connection and schema
│   ├── models/          # Job dataclass
│   ├── repositories/    # SQLite CRUD operations
│   ├── services/        # Business logic and validation
│   ├── cli/             # Command-line interface
│   └── utils/           # Helper utilities (e.g., CSV export)
├── tests/               # Automated tests (pytest)
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
