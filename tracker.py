"""
tracker.py
==========
Defines the ExpenseTracker class: manages a collection of Expense objects,
handles CSV persistence, and provides category/monthly data analysis.
Chart generation lives separately in charts.py.
"""

import csv
import os
from collections import defaultdict

from expense import Expense
from utils import current_month_str, format_currency, text_bar, normalize_category


class ExpenseTracker:
    """Manages expenses: storage, loading/saving, and analysis."""

    CSV_HEADERS = ["Date", "Category", "Amount", "Description"]

    def __init__(self, data_file="expenses.csv"):
        self.data_file = data_file
        self.expenses = []
        self.load_from_csv()

    # ---------------- File Handling ----------------
    def load_from_csv(self):
        """Load expenses from the CSV file if it exists."""
        self.expenses = []
        if os.path.exists(self.data_file):
            with open(self.data_file, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    if row:
                        self.expenses.append(Expense.from_row(row))

    def save_to_csv(self):
        """Persist all expenses to the CSV file (overwrite)."""
        with open(self.data_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.CSV_HEADERS)
            for exp in self.expenses:
                writer.writerow(exp.to_row())

    def export_csv(self, export_path):
        """Export current expenses to a chosen CSV path (for sharing/backup)."""
        with open(export_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.CSV_HEADERS)
            for exp in self.expenses:
                writer.writerow(exp.to_row())
        return export_path

    # ---------------- Core Operations ----------------
    def add_expense(self, amount, category, description="", date=None):
        """Add a new expense and persist it immediately."""
        expense = Expense(amount, category, description, date)
        self.expenses.append(expense)
        self.save_to_csv()
        return expense

    def delete_expense(self, index):
        """Delete an expense by its index (0-based) in self.expenses."""
        if 0 <= index < len(self.expenses):
            removed = self.expenses.pop(index)
            self.save_to_csv()
            return removed
        raise IndexError("Invalid expense index")

    def edit_expense(self, index, amount=None, category=None, description=None, date=None):
        """
        Edit an existing expense by its index (0-based) in self.expenses.
        Only the fields passed in (not None) are updated; everything else
        is left as-is. Persists the change immediately.
        """
        if not (0 <= index < len(self.expenses)):
            raise IndexError("Invalid expense index")

        expense = self.expenses[index]

        if amount is not None:
            expense.amount = round(float(amount), 2)
        if category is not None:
            expense.category = normalize_category(category)
        if description is not None:
            expense.description = description.strip()
        if date is not None:
            expense.date = date

        self.save_to_csv()
        return expense

    def total_spent(self):
        return round(sum(e.amount for e in self.expenses), 2)

    # ---------------- Data Analysis ----------------
    def category_totals(self):
        """Return a dict {category: total_amount}, sorted highest first."""
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e.category] += e.amount
        return dict(sorted(totals.items(), key=lambda x: -x[1]))

    def monthly_totals(self):
        """Return a dict {YYYY-MM: total_amount}, sorted chronologically."""
        totals = defaultdict(float)
        for e in self.expenses:
            totals[e.month] += e.amount
        return dict(sorted(totals.items()))

    def monthly_report(self, month=None):
        """
        Generate a report for a given month (YYYY-MM). Defaults to current month.
        Returns a dict with total, category breakdown, and expense count.
        """
        if month is None:
            month = current_month_str()

        month_expenses = [e for e in self.expenses if e.month == month]
        cat_totals = defaultdict(float)
        for e in month_expenses:
            cat_totals[e.category] += e.amount

        return {
            "month": month,
            "total": round(sum(e.amount for e in month_expenses), 2),
            "count": len(month_expenses),
            "by_category": dict(sorted(cat_totals.items(), key=lambda x: -x[1])),
            "average_per_expense": round(
                sum(e.amount for e in month_expenses) / len(month_expenses), 2
            ) if month_expenses else 0.0,
        }

    def top_category(self):
        """Return the (category, amount) with the highest total spend."""
        totals = self.category_totals()
        if not totals:
            return None, 0
        return next(iter(totals.items()))

    def print_summary(self):
        """Print a readable summary of all-time spending to the console."""
        print("\n" + "=" * 50)
        print("           EXPENSE TRACKER SUMMARY")
        print("=" * 50)
        print(f"Total Expenses Logged : {len(self.expenses)}")
        print(f"Total Amount Spent    : {format_currency(self.total_spent())}")

        top_cat, top_amt = self.top_category()
        if top_cat:
            print(f"Top Spending Category : {top_cat} ({format_currency(top_amt)})")

        total = self.total_spent()
        print("\nCategory-wise Breakdown:")
        for cat, amt in self.category_totals().items():
            pct = (amt / total * 100) if total else 0
            print(f"  {cat:<18} {format_currency(amt):>12}  ({pct:5.1f}%) {text_bar(pct)}")
        print("=" * 50 + "\n")
