import csv
from datetime import datetime

def validate_date(date_str):
    """Validates if the date string is in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def validate_amount(amount):
    """Validates if the amount is a positive number."""
    try:
        val = float(amount)
        return val > 0
    except ValueError:
        return False

def export_to_csv(expenses, filename):
    """Exports the list of expenses to a CSV file."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['id', 'date', 'category', 'amount', 'description']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for expense in expenses:
                # Convert sqlite3.Row to dict
                writer.writerow(dict(expense))
        return True
    except IOError as e:
        print(f"Error writing to CSV: {e}")
        return False
