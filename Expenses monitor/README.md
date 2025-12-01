# Expense Monitoring System

A simple, command-line based expense monitoring system built with Python and SQLite.

## Features
- Add, list, edit, and delete expenses.
- Filter expenses by date range and category.
- View a summary of total spending by category.
- Export expenses to a CSV file.
- Data is stored locally in a SQLite database (`data/expenses.db`).

## Installation

1.  **Prerequisites**: Python 3.11+ installed.
2.  **Clone/Download**: Ensure you have the project files in a folder.
3.  **Install Dependencies** (Optional but recommended for better output):
    ```bash
    pip install -r requirements.txt
    ```
    *Note: The system works without `tabulate`, but the output is prettier with it.*

## Usage

Run the system using `python expense_monitor/main.py`.

### Examples

**1. Add an Expense**
```bash
python expense_monitor/main.py add --date 2025-01-01 --category Food --amount 120 --desc "Lunch"
```

**2. List Expenses**
```bash
python expense_monitor/main.py list
python expense_monitor/main.py list --category Food
python expense_monitor/main.py list --start-date 2025-01-01 --end-date 2025-01-31
```

**3. Edit an Expense**
```bash
python expense_monitor/main.py edit --id 1 --amount 150 --desc "Fancy Lunch"
```

**4. Delete an Expense**
```bash
python expense_monitor/main.py delete --id 1
```

**5. View Summary**
```bash
python expense_monitor/main.py summary
```

**6. Export to CSV**
```bash
python expense_monitor/main.py export --file report.csv
```

## Project Structure
- `expense_monitor/`: Source code package.
- `data/`: Database storage (created automatically).
- `requirements.txt`: Dependencies.

## Notes
- No data is sent online. Everything is local.
- You can manually push this folder to GitHub if desired.
