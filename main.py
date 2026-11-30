"""
main.py
-------
Smart Expense & Budget Tracker - entry point.
Shows the main menu, reads user input, and calls functions from
storage.py (files) and analytics.py (calculations).

Run with:  python main.py
"""

from datetime import datetime

from storage import (
    CATEGORIES,
    load_expenses,
    save_expenses,
    get_next_id,
    load_budget,
    save_budget,
)
from analytics import (
    get_month_total,
    print_budget_status,
    print_expenses_table,
    print_analytics,
    search_by_keyword,
    filter_by_category,
    filter_by_date,
)

DOUBLE_LINE = "=" * 40
MAX_AMOUNT = 10_000_000        # sanity limit for one expense / budget (Rs. 1 crore)


# ------------------------------------------------------- input helpers ---

def print_header(title):
    """Print a section title in a consistent style."""
    print("\n" + DOUBLE_LINE)
    print(title.center(40))
    print(DOUBLE_LINE)


def get_positive_amount(prompt):
    """Keep asking until the user types a number greater than 0."""
    while True:
        text = input(prompt).strip().replace(",", "")
        try:
            value = float(text)
        except ValueError:
            print("  [!] Invalid amount. Enter numbers only (e.g. 150 or 49.50).")
            continue

        if value != value or value in (float("inf"), float("-inf")):
            print("  [!] Invalid amount. Enter a normal number.")   # rejects 'nan'/'inf'
        elif value <= 0:
            print("  [!] Amount must be greater than 0 (no negative or zero values).")
        elif value > MAX_AMOUNT:
            print(f"  [!] Amount is too large (maximum Rs. {MAX_AMOUNT:,}).")
        else:
            return round(value, 2)


def get_menu_number(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and low <= int(text) <= high:
            return int(text)
        print(f"  [!] Please enter a number from {low} to {high}.")


def choose_category():
    """Show the category list and return the chosen category name."""
    print("\n  Categories:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"    {number}. {category}")
    choice = get_menu_number(f"  Choose a category (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    return CATEGORIES[choice - 1]


def get_valid_date(prompt):
    """Ask for a date (YYYY-MM-DD) or month (YYYY-MM). Return it, or None if invalid."""
    text = input(prompt).strip()
    for date_format in ("%Y-%m-%d", "%Y-%m"):
        try:
            parsed = datetime.strptime(text, date_format)
            # Re-format so '2026-11-5' becomes '2026-11-05'
            return parsed.strftime(date_format)
        except ValueError:
            pass
    return None


def ask_yes_no(prompt):
    """Return True for y/yes and False for n/no; keep asking otherwise."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  [!] Please type y or n.")


def current_month():
    return datetime.now().strftime("%Y-%m")


# ------------------------------------------------------- menu options ---

def add_expense(expenses, budget):
    """Option 1: Add a new expense and save it immediately."""
    print_header("ADD NEW EXPENSE")
    category = choose_category()

    while True:
        description = input("  Description (e.g. Bus ticket, Lunch): ").strip()
        if not description:
            print("  [!] Description cannot be empty.")
        elif len(description) > 50:
            print("  [!] Description is too long (maximum 50 characters).")
        else:
            break

    amount = get_positive_amount("  Amount (Rs.): ")

    expense = {
        "id": get_next_id(expenses),
        "date": datetime.now().strftime("%Y-%m-%d"),   # today's date, automatic
        "category": category,
        "description": description,
        "amount": amount,
    }
    expenses.append(expense)

    if save_expenses(expenses):
        print(f"\n  [OK] Expense #{expense['id']} saved: {category} - "
              f"{description} - Rs. {amount:.2f} on {expense['date']}")
    else:
        expenses.remove(expense)
        return

    # Show a warning straight away if this expense pushed the budget over a limit
    if budget > 0:
        print()
        month = current_month()
        print_budget_status(get_month_total(expenses, month), budget, month)


def view_expenses(expenses):
    """Option 2: Show every recorded expense."""
    print_header("ALL EXPENSES")
    print_expenses_table(expenses)


def view_analytics(expenses):
    """Option 3: Show totals, category percentages, charts and monthly summary."""
    print_header("EXPENSE ANALYTICS")
    print_analytics(expenses)


def set_budget(budget):
    """Option 4: Set or update the monthly budget. Returns the (new) budget."""
    print_header("SET MONTHLY BUDGET")
    if budget > 0:
        print(f"  Current monthly budget: Rs. {budget:.2f}")
    else:
        print("  No budget set yet.")

    new_budget = get_positive_amount("  Enter new monthly budget (Rs.): ")
    if save_budget(new_budget):
        print(f"  [OK] Monthly budget set to Rs. {new_budget:.2f}")
        return new_budget
    return budget


def check_budget(expenses, budget):
    """Option 5: Show budget usage for the current month."""
    print_header("BUDGET STATUS")
    month = current_month()
    print_budget_status(get_month_total(expenses, month), budget, month)


def search_expenses(expenses):
    """Option 6: Search descriptions and categories for a keyword."""
    print_header("SEARCH EXPENSES")
    if not expenses:
        print("  No expenses to search.")
        return

    keyword = input("  Enter keyword to search: ").strip()
    if not keyword:
        print("  [!] Search keyword cannot be empty.")
        return

    matches = search_by_keyword(expenses, keyword)
    if matches:
        print(f"\n  Found {len(matches)} record(s) matching '{keyword}':")
        print_expenses_table(matches)
    else:
        print(f"  No expenses found matching '{keyword}'.")


def filter_expenses(expenses):
    """Option 7: Filter by category or by date/month."""
    print_header("FILTER EXPENSES")
    if not expenses:
        print("  No expenses to filter.")
        return

    print("  1. Filter by category")
    print("  2. Filter by date (YYYY-MM-DD) or month (YYYY-MM)")
    choice = get_menu_number("  Choose (1-2): ", 1, 2)

    if choice == 1:
        category = choose_category()
        matches = filter_by_category(expenses, category)
        label = f"category '{category}'"
    else:
        date_text = get_valid_date("  Enter date (e.g. 2026-11-05) or month (e.g. 2026-11): ")
        if date_text is None:
            print("  [!] Invalid date. Use YYYY-MM-DD or YYYY-MM format.")
            return
        matches = filter_by_date(expenses, date_text)
        label = f"date '{date_text}'"

    if matches:
        print(f"\n  {len(matches)} record(s) for {label}:")
        print_expenses_table(matches)
    else:
        print(f"  No expenses found for {label}.")


def delete_expense(expenses):
    """Option 8: Delete one expense by its ID after confirmation."""
    print_header("DELETE EXPENSE")
    if not expenses:
        print("  No expenses to delete.")
        return

    print_expenses_table(expenses)
    text = input("  Enter the ID to delete (0 to cancel): ").strip()
    if not text.isdigit():
        print("  [!] Invalid ID. Please enter a whole number.")
        return
    expense_id = int(text)
    if expense_id == 0:
        print("  Deletion cancelled.")
        return

    # Find the expense with this ID
    target = None
    for item in expenses:
        if item["id"] == expense_id:
            target = item
            break

    if target is None:
        print(f"  [!] No expense found with ID {expense_id}.")
        return

    print(f"\n  Selected: #{target['id']} | {target['date']} | {target['category']} | "
          f"{target['description']} | Rs. {target['amount']:.2f}")
    if not ask_yes_no("  Are you sure you want to delete this? (y/n): "):
        print("  Deletion cancelled.")
        return

    expenses.remove(target)
    if save_expenses(expenses):
        print(f"  [OK] Expense #{expense_id} deleted.")
    else:
        expenses.append(target)        # keep memory and file in sync if saving failed
        expenses.sort(key=lambda item: item["id"])


# ------------------------------------------------------------ main loop ---

def show_menu():
    print("\n" + DOUBLE_LINE)
    print("SMART EXPENSE TRACKER".center(40))
    print(DOUBLE_LINE)
    print()
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. View Expense Analytics")
    print("4. Set Monthly Budget")
    print("5. Check Budget Status")
    print("6. Search Expenses")
    print("7. Filter Expenses")
    print("8. Delete Expense")
    print("9. Exit")
    print()
    print(DOUBLE_LINE)


def main():
    expenses = load_expenses()
    budget = load_budget()
    print(f"\nWelcome! Loaded {len(expenses)} saved expense(s).")

    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_expense(expenses, budget)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            view_analytics(expenses)
        elif choice == "4":
            budget = set_budget(budget)
        elif choice == "5":
            check_budget(expenses, budget)
        elif choice == "6":
            search_expenses(expenses)
        elif choice == "7":
            filter_expenses(expenses)
        elif choice == "8":
            delete_expense(expenses)
        elif choice == "9":
            print("\nThank you for using Smart Expense Tracker. Your data is saved. Goodbye!")
            break
        else:
            print("  [!] Invalid choice. Please enter a number from 1 to 9.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed. All saved data is safe in expenses.csv.")
