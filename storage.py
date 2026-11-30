"""
storage.py
----------
All file handling for the Smart Expense Tracker:
  - expenses.csv : one row per expense (id, date, category, description, amount)
  - budget.txt   : a single number, the monthly budget

Every function here is safe to call even if the files are missing or empty.
"""

import csv
import os
from datetime import datetime

# Fixed categories stored as a TUPLE (they never change while the program runs)
CATEGORIES = (
    "Food",
    "Transport",
    "Books & Study",
    "Entertainment",
    "Utilities",
    "Other",
)

# Column names of the CSV file, in order (a LIST)
FIELDNAMES = ["id", "date", "category", "description", "amount"]

# Keep the data files next to this script, no matter where Python is run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXPENSE_FILE = os.path.join(BASE_DIR, "expenses.csv")
BUDGET_FILE = os.path.join(BASE_DIR, "budget.txt")


def load_expenses():
    """Read expenses.csv and return a list of dictionaries.

    Rows that are broken (missing columns, bad date, text instead of a number)
    are skipped.
    Rows without a valid ID (for example from an older version of the file)
    are given a new unique ID.
    """
    expenses = []
    if not os.path.exists(EXPENSE_FILE):
        return expenses

    rows_without_id = []
    try:
        with open(EXPENSE_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    # Normalise the date so '2026-11-5' becomes '2026-11-05'
                    date = datetime.strptime(row["date"].strip(), "%Y-%m-%d").strftime("%Y-%m-%d")
                    expense = {
                        "date": date,
                        "category": row["category"].strip(),
                        "description": row["description"].strip(),
                        "amount": float(row["amount"]),
                    }
                except (ValueError, KeyError, AttributeError):
                    continue  # skip a damaged row instead of crashing

                try:
                    expense["id"] = int(row.get("id"))
                    expenses.append(expense)
                except (ValueError, TypeError):
                    rows_without_id.append(expense)
    except OSError:
        print("  [!] Could not read expenses.csv. Starting with an empty list.")
        return []

    # Give rows without an ID the next free number
    for expense in rows_without_id:
        expense["id"] = get_next_id(expenses)
        expenses.append(expense)

    return expenses


def save_expenses(expenses):
    """Write the whole list of expenses back to expenses.csv."""
    try:
        with open(EXPENSE_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            for expense in expenses:
                writer.writerow({
                    "id": expense["id"],
                    "date": expense["date"],
                    "category": expense["category"],
                    "description": expense["description"],
                    "amount": f"{expense['amount']:.2f}",
                })
        return True
    except OSError:
        print("  [!] Error: could not save expenses.csv.")
        return False


def get_next_id(expenses):
    """Return a new unique ID: one more than the largest ID used so far."""
    largest = 0
    for expense in expenses:
        if expense["id"] > largest:
            largest = expense["id"]
    return largest + 1


def load_budget():
    """Read the monthly budget from budget.txt (0.0 means 'not set')."""
    if not os.path.exists(BUDGET_FILE):
        return 0.0
    try:
        with open(BUDGET_FILE, mode="r", encoding="utf-8") as file:
            text = file.read().strip()
        budget = float(text)
        if budget < 0:
            return 0.0
        return budget
    except (ValueError, OSError):
        return 0.0  # empty or corrupted file


def save_budget(budget):
    """Save the monthly budget to budget.txt."""
    try:
        with open(BUDGET_FILE, mode="w", encoding="utf-8") as file:
            file.write(f"{budget:.2f}")
        return True
    except OSError:
        print("  [!] Error: could not save budget.txt.")
        return False
