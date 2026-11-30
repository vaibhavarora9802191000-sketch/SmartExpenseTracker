"""
analytics.py
------------
Calculations, summaries, ASCII charts, budget alerts, searching and filtering.
These functions only work on the list of expenses; they never touch files.
"""

LINE = "-" * 72
BAR_WIDTH = 30          # number of characters in the longest bar
WARNING_LEVEL = 80      # percent of budget that triggers a warning


# ---------------------------------------------------------------- totals ---

def calculate_total(expenses):
    """Return the sum of all expense amounts."""
    total = 0.0
    for item in expenses:
        total += item["amount"]
    return total


def get_category_totals(expenses):
    """Return a dictionary {category: total amount spent}."""
    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0.0) + item["amount"]
    return totals


def get_highest_category(category_totals):
    """Return (category, amount) with the highest spending, or None if empty."""
    highest = None
    for category, amount in category_totals.items():
        if highest is None or amount > highest[1]:
            highest = (category, amount)
    return highest


def get_monthly_totals(expenses):
    """Return a dictionary {"YYYY-MM": total}, sorted by month."""
    totals = {}
    for item in expenses:
        month = item["date"][:7]          # "2026-11-05" -> "2026-11"
        totals[month] = totals.get(month, 0.0) + item["amount"]
    return dict(sorted(totals.items()))


def get_month_total(expenses, month):
    """Return the total spent in one month ("YYYY-MM")."""
    return calculate_total(filter_by_date(expenses, month))


def make_bar(value, maximum, width=BAR_WIDTH):
    """Return an ASCII bar like '##########' scaled so 'maximum' fills 'width'."""
    if maximum <= 0:
        return ""
    length = int((value / maximum) * width)
    if value > 0 and length == 0:
        length = 1                        # show at least one '#' for small values
    return "#" * length


# ---------------------------------------------------------------- budget ---

def get_budget_status(spent, budget):
    """Return a tuple (remaining, percent_used, status).

    status is one of: "NOT SET", "ON TRACK", "WARNING", "EXCEEDED".
    """
    if budget <= 0:
        return (0.0, 0.0, "NOT SET")

    remaining = budget - spent
    percent_used = (spent / budget) * 100

    if spent > budget:
        status = "EXCEEDED"
    elif percent_used >= WARNING_LEVEL:
        status = "WARNING"
    else:
        status = "ON TRACK"
    return (remaining, percent_used, status)


def print_budget_status(spent, budget, month):
    """Print the budget report for one month, with warnings and alerts."""
    remaining, percent_used, status = get_budget_status(spent, budget)

    if status == "NOT SET":
        print("  Monthly budget is not set yet. Use option 4 to set one.")
        print(f"  Spent in {month}    : Rs. {spent:.2f}")
        return

    filled = min(int(percent_used / 100 * BAR_WIDTH), BAR_WIDTH)
    usage_bar = "[" + "#" * filled + "-" * (BAR_WIDTH - filled) + "]"

    print(f"  Month             : {month}")
    print(f"  Monthly budget    : Rs. {budget:.2f}")
    print(f"  Spent this month  : Rs. {spent:.2f}")
    print(f"  Budget utilisation: {usage_bar} {percent_used:.1f}%")

    if status == "EXCEEDED":
        print(f"  Remaining         : Rs. 0.00")
        print(f"  [ALERT] Budget exceeded by Rs. {abs(remaining):.2f}!")
    elif status == "WARNING":
        print(f"  Remaining         : Rs. {remaining:.2f}")
        print(f"  [WARNING] You have used {percent_used:.1f}% of your budget. Spend carefully!")
    else:
        print(f"  Remaining         : Rs. {remaining:.2f}")
        print("  [OK] You are within your budget.")


# --------------------------------------------------------------- display ---

def print_expenses_table(expenses):
    """Print expenses as a neat table with their total."""
    if not expenses:
        print("  No expenses to show.")
        return

    print(LINE)
    print(f"  {'ID':<5}{'Date':<13}{'Category':<16}{'Description':<24}{'Amount':>12}")
    print(LINE)
    for item in expenses:
        description = item["description"]
        if len(description) > 22:
            description = description[:19] + "..."
        print(f"  {item['id']:<5}{item['date']:<13}{item['category']:<16}"
              f"{description:<24}{item['amount']:>12.2f}")
    print(LINE)
    print(f"  {'TOTAL (' + str(len(expenses)) + ' records)':<58}Rs. {calculate_total(expenses):>9.2f}")
    print(LINE)


def print_analytics(expenses):
    """Print total, category-wise spending with %, highest category and monthly summary."""
    if not expenses:
        print("  No expenses recorded yet. Add some expenses first.")
        return

    grand_total = calculate_total(expenses)
    category_totals = get_category_totals(expenses)
    largest = max(category_totals.values())

    print(f"\n  Total expenditure : Rs. {grand_total:.2f}")
    print(f"  Number of records : {len(expenses)}")
    print(f"  Average expense   : Rs. {grand_total / len(expenses):.2f}")

    print("\n  CATEGORY-WISE SPENDING")
    print(LINE)
    # Sort categories from highest to lowest spending
    for category, amount in sorted(category_totals.items(), key=lambda pair: pair[1], reverse=True):
        percent = (amount / grand_total) * 100
        bar = make_bar(amount, largest)
        print(f"  {category:<15}Rs. {amount:>9.2f} {percent:>6.1f}%  {bar}")
    print(LINE)

    name, amount = get_highest_category(category_totals)
    print(f"  Highest spending category: {name} (Rs. {amount:.2f}, "
          f"{amount / grand_total * 100:.1f}% of total)")

    print("\n  MONTHLY SUMMARY")
    print(LINE)
    monthly_totals = get_monthly_totals(expenses)
    biggest_month = max(monthly_totals.values())
    for month, amount in monthly_totals.items():
        count = len(filter_by_date(expenses, month))
        print(f"  {month:<10}Rs. {amount:>9.2f}  ({count:>2} records)  {make_bar(amount, biggest_month)}")
    print(LINE)


# ------------------------------------------------------- search & filter ---

def search_by_keyword(expenses, keyword):
    """Return expenses whose description or category contains the keyword."""
    keyword = keyword.strip().lower()
    matches = []
    for item in expenses:
        if keyword in item["description"].lower() or keyword in item["category"].lower():
            matches.append(item)
    return matches


def filter_by_category(expenses, category):
    """Return expenses that belong to exactly this category."""
    matches = []
    for item in expenses:
        if item["category"].lower() == category.lower():
            matches.append(item)
    return matches


def filter_by_date(expenses, date_text):
    """Return expenses on a date ("YYYY-MM-DD") or in a month ("YYYY-MM")."""
    matches = []
    for item in expenses:
        if item["date"].startswith(date_text):
            matches.append(item)
    return matches
