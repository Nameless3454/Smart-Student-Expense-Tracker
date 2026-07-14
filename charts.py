"""
charts.py
=========
Chart generation for the Expense Tracker: category pie chart and
monthly spending bar chart. Functions take plain data (dicts) rather
than a tracker instance, keeping this module decoupled and reusable.
"""

import matplotlib.pyplot as plt


def plot_category_pie(category_totals, save_path="category_breakdown.png", show=False):
    """
    Generate a pie chart of spending by category.
    category_totals: dict {category_name: total_amount}
    """
    if not category_totals:
        print("No data to plot.")
        return None

    labels = list(category_totals.keys())
    values = list(category_totals.values())

    plt.figure(figsize=(7, 7))
    colors = plt.cm.Set3.colors
    plt.pie(
        values, labels=labels, autopct="%1.1f%%",
        startangle=140, colors=colors,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5}
    )
    plt.title("Spending by Category", fontsize=14, fontweight="bold")
    plt.axis("equal")
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    if show:
        plt.show()
    plt.close()
    return save_path


def plot_monthly_bar(monthly_totals, save_path="monthly_spending.png", show=False):
    """
    Generate a bar chart of spending by month.
    monthly_totals: dict {'YYYY-MM': total_amount}
    """
    if not monthly_totals:
        print("No data to plot.")
        return None

    months = list(monthly_totals.keys())
    values = list(monthly_totals.values())

    plt.figure(figsize=(9, 5))
    bars = plt.bar(months, values, color="#4C72B0", edgecolor="white")
    for bar, val in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2, bar.get_height() + max(values) * 0.01,
            f"Rs.{val:.0f}", ha="center", va="bottom", fontsize=9
        )
    plt.title("Monthly Spending Trend", fontsize=14, fontweight="bold")
    plt.xlabel("Month")
    plt.ylabel("Amount Spent (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    if show:
        plt.show()
    plt.close()
    return save_path


def generate_all_charts(tracker, category_chart="category_breakdown.png",
                         monthly_chart="monthly_spending.png"):
    """Convenience function: generate both charts from a tracker instance."""
    pie_path = plot_category_pie(tracker.category_totals(), category_chart)
    bar_path = plot_monthly_bar(tracker.monthly_totals(), monthly_chart)
    return pie_path, bar_path
