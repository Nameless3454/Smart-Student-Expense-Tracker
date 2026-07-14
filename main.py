"""
main.py
=======
The Smart Student Expense Tracker.
"""

from tracker import ExpenseTracker
from expense import Expense
from charts import plot_category_pie, plot_monthly_bar
from utils import is_valid_date

MENU = """
------------------------------------------
   SMART STUDENT EXPENSE TRACKER
------------------------------------------
1. Add expense
2. View all expenses
3. Category-wise summary
4. Monthly report
5. Export to CSV
6. Generate charts
7. Delete an expense
8. Edit an expense
0. Exit
------------------------------------------
"""


def add_expense_flow(tracker):
    amount = input("Amount: Rs.").strip()
    print("Categories:", ", ".join(Expense.VALID_CATEGORIES))
    category = input("Category: ").strip()
    description = input("Description (optional): ").strip()
    date = input("Date (YYYY-MM-DD, blank = today): ").strip() or None

    if date and not is_valid_date(date):
        print("Invalid date format. Use YYYY-MM-DD. Using today's date instead.")
        date = None

    try:
        exp = tracker.add_expense(amount, category, description, date)
        print(f"Added: {exp}")
    except ValueError:
        print("Invalid amount. Please enter a number.")


def view_expenses_flow(tracker):
    if not tracker.expenses:
        print("No expenses recorded yet.")
    for i, e in enumerate(tracker.expenses):
        print(f"[{i}] {e}")


def monthly_report_flow(tracker):
    month = input("Enter month (YYYY-MM, blank = current): ").strip() or None
    report = tracker.monthly_report(month)
    print(f"\nReport for {report['month']}")
    print(f"Total spent   : Rs.{report['total']:.2f}")
    print(f"Expenses count: {report['count']}")
    print(f"Avg / expense : Rs.{report['average_per_expense']:.2f}")
    for cat, amt in report["by_category"].items():
        print(f"  {cat:<18} Rs.{amt:.2f}")


def export_csv_flow(tracker):
    path = input("Export filename (default: exported_expenses.csv): ").strip()
    path = path or "exported_expenses.csv"
    tracker.export_csv(path)
    print(f"Exported to {path}")


def generate_charts_flow(tracker):
    p1 = plot_category_pie(tracker.category_totals())
    p2 = plot_monthly_bar(tracker.monthly_totals())
    print(f"Charts saved: {p1}, {p2}")


def delete_expense_flow(tracker):
    idx = input("Index of expense to delete: ").strip()
    try:
        removed = tracker.delete_expense(int(idx))
        print(f"Deleted: {removed}")
    except (ValueError, IndexError):
        print("Invalid index.")


def edit_expense_flow(tracker):
    if not tracker.expenses:
        print("No expenses recorded yet.")
        return

    for i, e in enumerate(tracker.expenses):
        print(f"[{i}] {e}")

    idx_input = input("Index of expense to edit: ").strip()
    try:
        idx = int(idx_input)
        current = tracker.expenses[idx]
    except (ValueError, IndexError):
        print("Invalid index.")
        return

    print(f"\nEditing: {current}")
    print("Leave a field blank to keep its current value.\n")

    amount = input(f"Amount [{current.amount}]: ").strip() or None
    print("Categories:", ", ".join(Expense.VALID_CATEGORIES))
    category = input(f"Category [{current.category}]: ").strip() or None
    description = input(f"Description [{current.description}]: ").strip() or None
    date = input(f"Date [{current.date}]: ").strip() or None

    if date and not is_valid_date(date):
        print("Invalid date format. Use YYYY-MM-DD. Keeping the original date.")
        date = None

    try:
        updated = tracker.edit_expense(
            idx, amount=amount, category=category,
            description=description, date=date
        )
        print(f"Updated: {updated}")
    except (ValueError, IndexError):
        print("Invalid amount or index. No changes made.")


def run_cli():
    tracker = ExpenseTracker(data_file="expenses.csv")

    actions = {
        "1": add_expense_flow,
        "2": view_expenses_flow,
        "3": lambda t: t.print_summary(),
        "4": monthly_report_flow,
        "5": export_csv_flow,
        "6": generate_charts_flow,
        "7": delete_expense_flow,
        "8": edit_expense_flow,
    }

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye! Keep tracking those expenses 💰")
            break

        action = actions.get(choice)
        if action:
            action(tracker)
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    run_cli()
