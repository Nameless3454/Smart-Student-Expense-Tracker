"""
utils.py
========
Small standalone helper functions shared across the app:
date validation/formatting, currency formatting, and text bar rendering.
Kept free of dependencies on Expense/Tracker so it can be reused anywhere.
"""

from datetime import datetime

VALID_CATEGORIES = [
    "Food", "Transport", "Books & Supplies", "Rent",
    "Entertainment", "Subscriptions", "Health", "Other"
]

DATE_FORMAT = "%Y-%m-%d"


def today_str():
    """Return today's date as YYYY-MM-DD."""
    return datetime.now().strftime(DATE_FORMAT)


def current_month_str():
    """Return the current month as YYYY-MM."""
    return datetime.now().strftime("%Y-%m")


def is_valid_date(date_str):
    """Check whether a string matches YYYY-MM-DD and is a real date."""
    try:
        datetime.strptime(date_str, DATE_FORMAT)
        return True
    except (ValueError, TypeError):
        return False


def normalize_category(category):
    """Return the category if valid, otherwise fall back to 'Other'."""
    return category if category in VALID_CATEGORIES else "Other"


def format_currency(amount, symbol="Rs."):
    """Format a number as a currency string, e.g. Rs.1234.50."""
    return f"{symbol}{amount:,.2f}"


def text_bar(percentage, scale=2, char="#"):
    """Return a simple ASCII bar proportional to a percentage (0-100)."""
    return char * int(percentage / scale)


def month_key(date_str):
    """Extract the YYYY-MM portion from a YYYY-MM-DD date string."""
    return date_str[:7]
