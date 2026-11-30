# Smart Expense & Budget Tracker

**Subject:** Computational Thinking and Programming (Python) — 2026CSAE100
**Type:** Python command-line application

---

## 1. Introduction

The Smart Expense & Budget Tracker is a menu-driven Python program that helps students record their daily expenses, sort them into categories, set a monthly budget and see where their money goes. All data is saved in simple files (`expenses.csv` and `budget.txt`), so nothing is lost when the program is closed.

## 2. Problem Identification

College students, especially those living in hostels, spend small amounts many times a day — mess, canteen, metro, mobile recharges, books and outings. Because each amount is small, it is easy to lose track. By the end of the month many students:

- do not know how much they have spent in total,
- do not know which category takes most of their money,
- notice too late that they have crossed their budget.

Writing expenses in a notebook is slow and does not give totals or percentages automatically.

## 3. Problem Statement

To design and build a simple, beginner-friendly Python application that lets a student record expenses with category, description, amount and date; stores them permanently in files; calculates totals, category-wise and monthly summaries; and warns the student when spending reaches 80% of the monthly budget or goes over it.

## 4. Objectives

1. Record expenses with a unique ID, category, description, amount and automatic date.
2. Store data permanently using a CSV file and a text file.
3. Calculate total spending, category-wise totals and percentages, the highest category and monthly totals.
4. Show spending visually using ASCII bar charts.
5. Let the user set a monthly budget and check how much of it is used.
6. Warn at 80% budget usage and alert when the budget is exceeded.
7. Search, filter and delete records safely.
8. Validate all input so the program never crashes on wrong data.

## 5. Scope of the Project

**In scope:** a single user on one computer, a fixed list of six categories, amounts in Indian Rupees, one monthly budget, a text-based (terminal) interface.

**Out of scope:** multiple user accounts, passwords, online/cloud sync, graphical interface, editing an existing expense (delete and re-add instead), income tracking.

## 6. Proposed Solution

A menu-driven program split into three Python modules:

- `main.py` shows the menu and talks to the user,
- `storage.py` reads and writes the files,
- `analytics.py` does all calculations, summaries, charts, searching and filtering.

When the program starts, it loads all expenses from `expenses.csv` into a **list of dictionaries** and the budget from `budget.txt`. Every change (add, delete, new budget) is saved to the file immediately. The budget check uses the spending of the **current month**, because the budget is monthly.

```
           +-----------+
  user --> |  main.py  |  menu, input, validation
           +-----------+
              |      |
              v      v
   +------------+  +--------------+
   | storage.py |  | analytics.py |
   +------------+  +--------------+
        |             totals, %, charts,
        v             budget alerts, search
  expenses.csv
  budget.txt
```

## 7. Technologies Used

| Item | Details |
|------|---------|
| Language | Python 3 (tested on Python 3.13; works on 3.8+) |
| Libraries | Standard library only: `csv`, `os`, `datetime` |
| Storage | CSV file (`expenses.csv`) and plain text file (`budget.txt`) |
| Interface | Command line / terminal |
| Version control | Git and GitHub |

No external packages are needed (see `requirements.txt`).

## 8. Python Concepts Demonstrated

| Concept | Where it is used |
|---------|------------------|
| Variables & data types (`int`, `float`, `str`, `bool`) | IDs are `int`, amounts `float`, descriptions `str`, `ask_yes_no()` returns `bool` |
| Lists | `expenses` list of records, `FIELDNAMES` in `storage.py` |
| Tuples | `CATEGORIES` in `storage.py`; `get_budget_status()` and `get_highest_category()` return tuples |
| Dictionaries | each expense is a dict; `get_category_totals()` and `get_monthly_totals()` build dicts |
| Conditional statements | menu choice in `main()`, budget levels in `get_budget_status()` |
| `for` loops | totals, searching, filtering, printing tables |
| `while` loops | main menu loop, re-asking for input until it is valid |
| User-defined functions | every feature is its own function |
| Modular programming & imports | three modules; `main.py` imports from `storage.py` and `analytics.py` |
| File handling | `open()` with `with` to read/write `budget.txt` and `expenses.csv` |
| CSV module | `csv.DictReader` and `csv.DictWriter` in `storage.py` |
| Exception handling | `try-except` for `ValueError`, `KeyError`, `OSError`, `KeyboardInterrupt`, `EOFError` |
| String manipulation | `.strip()`, `.lower()`, `.center()`, slicing `date[:7]`, f-string formatting, `"#" * n` bars |
| Input validation | `get_positive_amount()`, `get_menu_number()`, `get_valid_date()`, `ask_yes_no()` |

## 9. Project File Structure

```
SmartExpenseTracker/
├── main.py            # Main menu and program flow
├── storage.py         # CSV and text file operations
├── analytics.py       # Calculations, summaries, charts, alerts, search/filter
├── test_tracker.py    # Quick self-check of the calculation functions
├── expenses.csv       # Expense database (sample data included)
├── budget.txt         # Monthly budget (sample: 2000.00)
├── requirements.txt   # Dependencies (none - standard library only)
└── README.md          # This documentation
```

**Format of `expenses.csv`:**

```
id,date,category,description,amount
3,2026-11-01,Food,Hostel Mess & Tea,250.00
```

**Format of `budget.txt`:** a single number, e.g. `2000.00`.

## 10. Explanation of Each Module

### `storage.py` — file handling

| Function | Purpose |
|----------|---------|
| `load_expenses()` | Reads `expenses.csv` with `csv.DictReader` into a list of dicts. Returns an empty list if the file is missing or empty. Skips damaged rows (bad amount, bad date, missing column). Gives an ID to rows that have none and pads dates like `2026-11-5` to `2026-11-05`. |
| `save_expenses(expenses)` | Writes the whole list back to `expenses.csv` with `csv.DictWriter`. Returns `True`/`False`. |
| `get_next_id(expenses)` | Returns the largest existing ID + 1, so each new expense gets a unique ID. |
| `load_budget()` | Reads the budget from `budget.txt`. Returns `0.0` ("not set") if the file is missing, empty or not a number. |
| `save_budget(budget)` | Writes the budget to `budget.txt`. |

Constants: `CATEGORIES` (tuple of six categories), `FIELDNAMES` (CSV columns), and the file paths, which are always next to the script.

### `analytics.py` — calculations and display

| Function | Purpose |
|----------|---------|
| `calculate_total(expenses)` | Sum of all amounts. |
| `get_category_totals(expenses)` | Dict of total per category. |
| `get_highest_category(totals)` | `(category, amount)` with the most spending. |
| `get_monthly_totals(expenses)` | Dict of total per month (`"YYYY-MM"`), sorted. |
| `get_month_total(expenses, month)` | Total for one month. |
| `make_bar(value, maximum)` | Builds an ASCII bar of `#` characters scaled to the largest value. |
| `get_budget_status(spent, budget)` | Returns `(remaining, percent_used, status)` where status is `NOT SET`, `ON TRACK`, `WARNING` (≥ 80%) or `EXCEEDED` (> 100%). |
| `print_budget_status(spent, budget, month)` | Prints the budget report with a usage bar and the warning/alert message. |
| `print_expenses_table(expenses)` | Prints records as a table with a total row. |
| `print_analytics(expenses)` | Prints total, average, category-wise amounts with % and bars, highest category, and monthly summary with bars. |
| `search_by_keyword(expenses, keyword)` | Case-insensitive search in description and category. |
| `filter_by_category(expenses, category)` | Records in one category. |
| `filter_by_date(expenses, date_text)` | Records on one day (`YYYY-MM-DD`) or in one month (`YYYY-MM`). |

### `main.py` — menu and user interaction

| Function | Purpose |
|----------|---------|
| `get_positive_amount(prompt)` | Repeats until the user enters a number > 0 (rejects text, negatives, zero, `nan`, too-large values). |
| `get_menu_number(prompt, low, high)` | Repeats until a whole number in the range is entered. |
| `choose_category()` | Shows the categories and returns the chosen one. |
| `get_valid_date(prompt)` | Checks a date/month using `datetime.strptime`; returns `None` if invalid. |
| `ask_yes_no(prompt)` | Confirmation question, returns `True`/`False`. |
| `add_expense()` … `delete_expense()` | One function per menu option (1–8). |
| `show_menu()` / `main()` | Prints the menu and runs the `while True` loop until option 9. |

## 11. Instructions to Install and Run

1. Install **Python 3** from <https://www.python.org> (tick "Add Python to PATH" on Windows).
2. Download or clone the project:
   ```bash
   git clone https://github.com/bhavishya-shah-vanthX-N/SmartExpenseTracker.git
   cd SmartExpenseTracker
   ```
3. No packages need to be installed (`requirements.txt` is empty on purpose).
4. Run the program:
   ```bash
   python main.py        # Windows
   python3 main.py       # macOS / Linux
   ```
5. (Optional) Run the self-check:
   ```bash
   python test_tracker.py
   ```

To start with an empty tracker, delete `expenses.csv` and `budget.txt`; the program creates them again when you add an expense or set a budget.

## 12. Sample Input and Output

**Main menu**

```
========================================
         SMART EXPENSE TRACKER
========================================

1. Add New Expense
2. View All Expenses
3. View Expense Analytics
4. Set Monthly Budget
5. Check Budget Status
6. Search Expenses
7. Filter Expenses
8. Delete Expense
9. Exit

========================================
Enter your choice (1-9):
```

**Option 1 – Add New Expense (with wrong inputs first)**

```
  Choose a category (1-6): 9
  [!] Please enter a number from 1 to 6.
  Choose a category (1-6): 2
  Description (e.g. Bus ticket, Lunch): Train to Delhi
  Amount (Rs.): -50
  [!] Amount must be greater than 0 (no negative or zero values).
  Amount (Rs.): 500

  [OK] Expense #10 saved: Transport - Train to Delhi - Rs. 500.00 on 2026-11-29

  Month             : 2026-11
  Monthly budget    : Rs. 2000.00
  Spent this month  : Rs. 2139.00
  Budget utilisation: [##############################] 106.9%
  Remaining         : Rs. 0.00
  [ALERT] Budget exceeded by Rs. 139.00!
```

**Option 2 – View All Expenses**

```
------------------------------------------------------------------------
  ID   Date         Category        Description                   Amount
------------------------------------------------------------------------
  1    2026-10-20   Books & Study   Data Structures Tex...        350.00
  2    2026-10-25   Food            Birthday Treat for ...        220.00
  3    2026-11-01   Food            Hostel Mess & Tea             250.00
  ...
  9    2026-11-15   Food            Evening snacks                 50.00
------------------------------------------------------------------------
  TOTAL (9 records)                                         Rs.   2209.00
------------------------------------------------------------------------
```

**Option 3 – View Expense Analytics**

```
  Total expenditure : Rs. 2209.00
  Number of records : 9
  Average expense   : Rs. 245.44

  CATEGORY-WISE SPENDING
------------------------------------------------------------------------
  Food           Rs.    660.00   29.9%  ##############################
  Books & Study  Rs.    530.00   24.0%  ########################
  Transport      Rs.    400.00   18.1%  ##################
  Entertainment  Rs.    320.00   14.5%  ##############
  Utilities      Rs.    299.00   13.5%  #############
------------------------------------------------------------------------
  Highest spending category: Food (Rs. 660.00, 29.9% of total)

  MONTHLY SUMMARY
------------------------------------------------------------------------
  2026-10   Rs.    570.00  ( 2 records)  ##########
  2026-11   Rs.   1639.00  ( 7 records)  ##############################
------------------------------------------------------------------------
```

**Option 5 – Check Budget Status (80% warning)**

```
  Month             : 2026-11
  Monthly budget    : Rs. 2000.00
  Spent this month  : Rs. 1639.00
  Budget utilisation: [########################------] 82.0%
  Remaining         : Rs. 361.00
  [WARNING] You have used 82.0% of your budget. Spend carefully!
```

**Option 6 – Search** (`metro`) → shows the Metro Card Recharge record. Searching `xyz` prints `No expenses found matching 'xyz'.`

**Option 7 – Filter** → by category (e.g. Food → 4 records) or by date `2026-11-05` / month `2026-10`. Invalid dates such as `2026/11/05` print `[!] Invalid date. Use YYYY-MM-DD or YYYY-MM format.`

**Option 8 – Delete Expense**

```
  Enter the ID to delete (0 to cancel): 99
  [!] No expense found with ID 99.
  ...
  Enter the ID to delete (0 to cancel): 10

  Selected: #10 | 2026-11-29 | Transport | Train to Delhi | Rs. 500.00
  Are you sure you want to delete this? (y/n): y
  [OK] Expense #10 deleted.
```

> Note: the "Spent this month" figure depends on today's date. The sample data is from October–November 2026.

## 13. Features

- Unique ID and automatic date for every expense.
- Six fixed categories chosen from a numbered list (no spelling mistakes).
- Permanent storage in `expenses.csv` and `budget.txt`; data survives restarts.
- Works even if the files are missing, empty or partly damaged.
- Total, average, category-wise totals and percentages, highest category, monthly summary.
- ASCII bar charts for categories, months and budget utilisation.
- Budget warning at 80% and alert above 100%, shown after adding an expense and in option 5.
- Keyword search, filter by category, filter by date or month.
- Delete by ID with a y/n confirmation.
- Input validation everywhere; `Ctrl+C` exits cleanly.

## 14. Limitations

- Only one user and one budget; no login.
- Categories are fixed in the code (edit `CATEGORIES` in `storage.py` to change them).
- The date is always today's date; past expenses cannot be back-dated from the menu.
- An expense cannot be edited, only deleted and added again.
- Very long descriptions (over 50 characters) are not allowed, and long ones are shortened in tables.
- The CSV file can be opened in Excel, but editing it by hand with wrong values will cause those rows to be skipped.

## 15. Conclusion

The Smart Expense & Budget Tracker solves a real everyday problem for students using only core Python. It shows how lists, tuples, dictionaries, loops, functions, modules, file handling, the CSV module and exception handling work together in a complete program. The project was tested for normal use, wrong inputs, missing or damaged files, the 80% and 100% budget limits, and data persistence after restarting. In future it could be extended with editable expenses, custom categories, income tracking, or a graphical interface.
