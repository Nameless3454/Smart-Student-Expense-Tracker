"""
expense.py
==========
Defines the Expense class: a single expense record, its validation,
and its conversion to/from a CSV row.
"""

from utils import VALID_CATEGORIES, normalize_category, today_str, month_key


class Expense:
    """A single expense entry."""

    VALID_CATEGORIES = VALID_CATEGORIES

    def __init__(self, amount, category, description="", date=None):
        self.amount = round(float(amount), 2)
        self.category = normalize_category(category)
        self.description = description.strip()
        self.date = date if date else today_str()

    @property
    def month(self):
        """Return the month key (YYYY-MM) for grouping."""
        return month_key(self.date)

    def to_row(self):
        """Convert to a CSV row (list of strings)."""
        return [self.date, self.category, f"{self.amount:.2f}", self.description]

    @classmethod
    def from_row(cls, row):
        """Build an Expense from a CSV row: [date, category, amount, description]."""
        date, category, amount, description = row
        return cls(amount=amount, category=category, description=description, date=date)

    def __repr__(self):
        return (f"<Expense {self.date} | {self.category:<18} | "
                f"Rs.{self.amount:>8.2f} | {self.description}>")
