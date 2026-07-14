"""
demo.py
=======
Seeds sample expense data and showcases every feature of the modular
Smart Student Expense Tracker (analysis + charts + export).
Run this to see the tracker in action without manual CLI input.
"""

from tracker import ExpenseTracker
from charts import plot_category_pie, plot_monthly_bar

SAMPLE_EXPENSES = [
    (250, "Food", "Canteen lunch", "2026-05-03"),
    (60, "Transport", "Bus pass top-up", "2026-05-04"),
    (1200, "Books & Supplies", "Semester textbooks", "2026-05-05"),
    (150, "Entertainment", "Movie night", "2026-05-10"),
    (499, "Subscriptions", "Spotify + Netflix split", "2026-05-12"),
    (300, "Food", "Groceries", "2026-05-15"),
    (80, "Transport", "Auto rickshaw", "2026-05-18"),
    (5000, "Rent", "Hostel rent", "2026-05-01"),
    (220, "Health", "Pharmacy", "2026-05-20"),
    (100, "Food", "Coffee with friends", "2026-05-25"),
    (270, "Food", "Canteen lunch", "2026-06-02"),
    (60, "Transport", "Bus pass top-up", "2026-06-03"),
    (350, "Entertainment", "Concert ticket", "2026-06-08"),
    (5000, "Rent", "Hostel rent", "2026-06-01"),
    (499, "Subscriptions", "Spotify + Netflix split", "2026-06-12"),
    (150, "Food", "Weekend groceries", "2026-06-14"),
    (90, "Transport", "Cab ride", "2026-06-20"),
    (600, "Books & Supplies", "Notebooks & stationery", "2026-06-22"),
    (200, "Health", "Doctor visit", "2026-06-25"),
    (120, "Other", "Miscellaneous", "2026-06-27"),
]


def main():
    tracker = ExpenseTracker(data_file="expenses.csv")

    # Only seed if the CSV is empty (avoid duplicating on repeated runs)
    if not tracker.expenses:
        print("Seeding sample data...")
        for amount, category, desc, date in SAMPLE_EXPENSES:
            tracker.add_expense(amount, category, desc, date)

    # 1. Overall summary
    tracker.print_summary()

    # 2. Monthly report for May and June
    for month in ["2026-05", "2026-06"]:
        report = tracker.monthly_report(month)
        print(f"--- Report for {report['month']} ---")
        print(f"Total   : Rs.{report['total']:.2f}")
        print(f"Count   : {report['count']} expenses")
        print(f"Average : Rs.{report['average_per_expense']:.2f}")
        for cat, amt in report["by_category"].items():
            print(f"   {cat:<18} Rs.{amt:.2f}")
        print()

    # 3. Export CSV
    tracker.export_csv("exported_expenses.csv")
    print("Exported all expenses to exported_expenses.csv")

    # 4. Generate charts
    pie_path = plot_category_pie(tracker.category_totals(), "category_breakdown.png")
    bar_path = plot_monthly_bar(tracker.monthly_totals(), "monthly_spending.png")
    print(f"Saved charts: {pie_path}, {bar_path}")


if __name__ == "__main__":
    main()
