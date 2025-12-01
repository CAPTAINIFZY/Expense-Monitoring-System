import argparse
import sys
from db import init_db
from models import (
    add_expense,
    get_all_expenses,
    get_expense_by_id,
    update_expense,
    delete_expense,
    get_summary_by_category
)
from utils import validate_date, validate_amount, export_to_csv

try:
    from tabulate import tabulate
    HAS_TABULATE = True
except ImportError:
    HAS_TABULATE = False

def print_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    if HAS_TABULATE:
        headers = ["ID", "Date", "Category", "Amount", "Description"]
        data = [[e['id'], e['date'], e['category'], e['amount'], e['description']] for e in expenses]
        print(tabulate(data, headers=headers, tablefmt="grid"))
    else:
        print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':<10} {'Description'}")
        print("-" * 60)
        for e in expenses:
            print(f"{e['id']:<5} {e['date']:<12} {e['category']:<15} {e['amount']:<10.2f} {e['description']}")

def handle_add(args):
    if not validate_date(args.date):
        print("Invalid date format. Please use YYYY-MM-DD.")
        return
    if not validate_amount(args.amount):
        print("Invalid amount. Please enter a positive number.")
        return
    
    if add_expense(args.date, args.category, float(args.amount), args.desc):
        print("Expense added successfully.")
    else:
        print("Failed to add expense.")

def handle_list(args):
    filters = {}
    if args.category:
        filters['category'] = args.category
    if args.start_date:
        if not validate_date(args.start_date):
            print("Invalid start date format.")
            return
        filters['start_date'] = args.start_date
    if args.end_date:
        if not validate_date(args.end_date):
            print("Invalid end date format.")
            return
        filters['end_date'] = args.end_date
    
    expenses = get_all_expenses(filters)
    print_expenses(expenses)

def handle_edit(args):
    expense = get_expense_by_id(args.id)
    if not expense:
        print(f"Expense with ID {args.id} not found.")
        return

    updates = {}
    if args.date:
        if not validate_date(args.date):
            print("Invalid date format.")
            return
        updates['date'] = args.date
    if args.category:
        updates['category'] = args.category
    if args.amount:
        if not validate_amount(args.amount):
            print("Invalid amount.")
            return
        updates['amount'] = float(args.amount)
    if args.desc:
        updates['description'] = args.desc
    
    if not updates:
        print("No changes provided.")
        return

    if update_expense(args.id, updates):
        print("Expense updated successfully.")
    else:
        print("Failed to update expense.")

def handle_delete(args):
    if delete_expense(args.id):
        print("Expense deleted successfully.")
    else:
        print("Failed to delete expense (ID might not exist).")

def handle_summary(args):
    summary = get_summary_by_category()
    if not summary:
        print("No expenses to summarize.")
        return

    if HAS_TABULATE:
        headers = ["Category", "Total Amount"]
        data = [[row['category'], row['total']] for row in summary]
        print(tabulate(data, headers=headers, tablefmt="grid"))
    else:
        print(f"{'Category':<20} {'Total Amount':<15}")
        print("-" * 35)
        for row in summary:
            print(f"{row['category']:<20} {row['total']:<15.2f}")

def handle_export(args):
    expenses = get_all_expenses()
    if export_to_csv(expenses, args.file):
        print(f"Expenses exported to {args.file} successfully.")
    else:
        print("Failed to export expenses.")

def main():
    init_db()
    
    parser = argparse.ArgumentParser(description="Expense Monitoring System")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add Command
    parser_add = subparsers.add_parser('add', help='Add a new expense')
    parser_add.add_argument('--date', required=True, help='Date (YYYY-MM-DD)')
    parser_add.add_argument('--category', required=True, help='Category (e.g., Food, Travel)')
    parser_add.add_argument('--amount', required=True, help='Amount')
    parser_add.add_argument('--desc', default='', help='Description')

    # List Command
    parser_list = subparsers.add_parser('list', help='List expenses')
    parser_list.add_argument('--category', help='Filter by category')
    parser_list.add_argument('--start-date', help='Filter by start date (YYYY-MM-DD)')
    parser_list.add_argument('--end-date', help='Filter by end date (YYYY-MM-DD)')

    # Edit Command
    parser_edit = subparsers.add_parser('edit', help='Edit an expense')
    parser_edit.add_argument('--id', required=True, type=int, help='Expense ID')
    parser_edit.add_argument('--date', help='New Date (YYYY-MM-DD)')
    parser_edit.add_argument('--category', help='New Category')
    parser_edit.add_argument('--amount', help='New Amount')
    parser_edit.add_argument('--desc', help='New Description')

    # Delete Command
    parser_delete = subparsers.add_parser('delete', help='Delete an expense')
    parser_delete.add_argument('--id', required=True, type=int, help='Expense ID')

    # Summary Command
    parser_summary = subparsers.add_parser('summary', help='Show summary by category')

    # Export Command
    parser_export = subparsers.add_parser('export', help='Export expenses to CSV')
    parser_export.add_argument('--file', required=True, help='Output CSV filename')

    args = parser.parse_args()

    if args.command == 'add':
        handle_add(args)
    elif args.command == 'list':
        handle_list(args)
    elif args.command == 'edit':
        handle_edit(args)
    elif args.command == 'delete':
        handle_delete(args)
    elif args.command == 'summary':
        handle_summary(args)
    elif args.command == 'export':
        handle_export(args)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
