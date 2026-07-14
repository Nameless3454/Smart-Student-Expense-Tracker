# Smart Student Expense Tracker 📊

A modular Python command-line expense tracker built with OOP, CSV file
handling, and data analysis + visualization.

## Project Structure
```
expense_tracker/
│
├── main.py              # CLI entry point — menu, wires everything together
├── expense.py            # Expense class (a single expense record)
├── tracker.py             # ExpenseTracker class (storage, CRUD, analysis)
├── charts.py               # Chart generation (pie chart, bar chart)
├── utils.py                 # Shared helpers (dates, currency, categories)
├── expenses.csv              # Persisted expense data (auto-created)
├── demo.py                    # Seeds sample data & demos every feature
├── requirements.txt            # Python dependencies
└── README.md
```

## Module responsibilities

| Module | Responsibility |
|---|---|
| `utils.py` | Standalone helpers: date validation/formatting, currency formatting, category list, ASCII bar rendering. No dependency on other modules. |
| `expense.py` | The `Expense` class — one expense record, its validation, and CSV row conversion. |
| `tracker.py` | The `ExpenseTracker` class — loads/saves CSV, adds/deletes expenses, computes category & monthly totals, prints summaries. |
| `charts.py` | Pure chart functions (`plot_category_pie`, `plot_monthly_bar`) that take plain data dicts — decoupled from the tracker so they're reusable/testable on their own. |
| `main.py` | Interactive CLI menu that ties `tracker`, `expense`, and `charts` together. |
| `demo.py` | Non-interactive script that seeds sample data and exercises every feature — good for a quick demo or screenshot. |

## Features
- **Add expenses** — amount, category, description, date (with validation)
- **Category-wise spending** — totals & percentage breakdown per category
- **Monthly report** — total, count, average, and category split for any month
- **Export CSV** — save your data anywhere as a `.csv`
- **Charts** — pie chart (spending by category) and bar chart (spending by month)

## Usage

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run the interactive CLI
```bash
python3 main.py
```

### Run the demo (sample data + full walkthrough)
```bash
python3 demo.py
```
This seeds ~20 realistic student expenses across two months and prints a full
summary, monthly reports, exports a CSV, and saves two chart images.

## Why split into modules?
- **`expense.py`** and **`tracker.py`** separate *what an expense is* from
  *how a collection of expenses is managed* — classic single-responsibility.
- **`charts.py`** takes plain dictionaries instead of a tracker object, so it
  has no circular dependency on `tracker.py` and can be reused or unit-tested
  independently of the rest of the app.
- **`utils.py`** holds logic with no state of its own (date/currency
  formatting), avoiding duplication between `expense.py`, `tracker.py`, and `main.py`.
- **`main.py`** stays thin — just wiring the CLI to the other modules — so the
  business logic is never tangled up with input/output handling.

## Sample Output

**Category breakdown (pie chart):** `category_breakdown.png`
**Monthly trend (bar chart):** `monthly_spending.png`

```
Total Expenses Logged : 20
Total Amount Spent    : Rs.15,198.00
Top Spending Category : Rent (Rs.10,000.00)

Category-wise Breakdown:
  Rent               Rs.10,000.00  ( 65.8%) ################################
  Books & Supplies    Rs.1,800.00  ( 11.8%) #####
  Food                Rs.1,070.00  (  7.0%) ###
  Subscriptions         Rs.998.00  (  6.6%) ###
  Entertainment         Rs.500.00  (  3.3%) #
  Health                Rs.420.00  (  2.8%) #
  Transport             Rs.290.00  (  1.9%)
  Other                 Rs.120.00  (  0.8%)
```

## Possible extensions
- Budget limits + overspending alerts
- Multi-user support
- A simple GUI (Tkinter) or web front-end (Flask/Streamlit)
- Recurring expense scheduling
- Unit tests per module (`test_expense.py`, `test_tracker.py`, `test_charts.py`)
