
# WellCart – Inventory and Order Management System

## Project Overview

WellCart is a Python-based inventory and order management system for an online pharmacy. It uses SQLite for database management and Pandas for data cleaning and analysis.

## Technologies Used

- Python 3
- SQLite
- Pandas
- Faker
- Python-dotenv
- Pytest
- Flake8

## Project Structure

- `main.py` – Command-line inventory and order management.
- `database.py` – Database connection and transaction handling.
- `schema.sql` – Database tables, relationships and constraints.
- `seed.py` – Generates synthetic sample data.
- `refill_reminder.py` – Checks prescription refill reminders.
- `data_cleaning.py` – Cleans and processes medicine data.
- `etl.py` – Extracts, cleans and loads public holiday data.
- `analysis.py` – SQL queries for business analysis.
- `view_analysis.py` – SQL view and Pandas cross-check.
- `index_analysis.py` – Database index and query performance analysis.
- `tests/` – Automated database tests.
- `data/` – CSV datasets.
- `logs/` – ETL execution logs.
- `reports/` – Test and code quality reports.
- `diagrams/` – Entity Relationship diagram.

## Installation and Setup

### 1. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the SQLite database

```bash
python3 -c "import sqlite3; conn=sqlite3.connect('wellcart.db'); conn.executescript(open('schema.sql').read()); conn.close()"
```

### 4. Generate sample data

```bash
python seed.py
```

Note: The seed script clears existing sample records before generating new data. Run it only when you intend to regenerate the sample dataset.

## Running the Application

Start the command-line application:

```bash
python main.py
```

The application provides medicine, customer and order management with add, view, update and delete operations.

## Running Other Project Modules

```bash
python refill_reminder.py
python data_cleaning.py
python etl.py
python analysis.py
python view_analysis.py
python index_analysis.py
```

The ETL pipeline uses the local `data/public_holidays.csv` file configured through the `HOLIDAY_CSV` variable in `.env`.

## Testing

Run automated tests:

```bash
pytest -v
```

Run code quality checks:

```bash
flake8 . --exclude=venv,.git,.pytest_cache
```

Saved results are available in the `reports/` directory.

## Database Design

The database uses relational tables with primary keys, foreign keys, unique constraints and check constraints. Foreign-key enforcement is enabled through SQLite.

## Limitations

- The project uses a local SQLite database.
- Public holiday data is supplied through a CSV file.
- The project uses synthetic sample data for testing and analysis.

## AI Assistance

AI assistance was used during development for guidance, debugging and code improvement.
