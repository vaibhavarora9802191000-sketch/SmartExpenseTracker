"""
test_tracker.py
---------------
Quick self-check for the calculation and filter functions.
Run with:  python test_tracker.py
It uses its own sample list, so expenses.csv and budget.txt are not touched.
"""

from analytics import (
    calculate_total, get_category_totals, get_highest_category, get_monthly_totals,
    get_budget_status, search_by_keyword, filter_by_category, filter_by_date, make_bar,
)
from storage import get_next_id

sample = [
    {"id": 1, "date": "2026-10-20", "category": "Food", "description": "Lunch", "amount": 100.0},
    {"id": 2, "date": "2026-11-05", "category": "Transport", "description": "Metro card", "amount": 300.0},
    {"id": 5, "date": "2026-11-06", "category": "Food", "description": "Snacks", "amount": 50.0},
]

assert calculate_total(sample) == 450.0
assert calculate_total([]) == 0.0
assert get_category_totals(sample) == {"Food": 150.0, "Transport": 300.0}
assert get_highest_category({"Food": 150.0, "Transport": 300.0}) == ("Transport", 300.0)
assert get_highest_category({}) is None
assert get_monthly_totals(sample) == {"2026-10": 100.0, "2026-11": 350.0}
assert get_next_id(sample) == 6 and get_next_id([]) == 1

# Budget alerts: below 80%, exactly 80%, exactly 100%, above 100%, not set
assert get_budget_status(700, 1000)[2] == "ON TRACK"
assert get_budget_status(800, 1000)[2] == "WARNING"
assert get_budget_status(1000, 1000)[2] == "WARNING"
assert get_budget_status(1200, 1000) == (-200, 120.0, "EXCEEDED")
assert get_budget_status(500, 0)[2] == "NOT SET"

assert len(search_by_keyword(sample, "METRO")) == 1           # case-insensitive
assert len(search_by_keyword(sample, "food")) == 2            # matches category too
assert search_by_keyword(sample, "pizza") == []
assert len(filter_by_category(sample, "Food")) == 2
assert len(filter_by_date(sample, "2026-11")) == 2            # whole month
assert len(filter_by_date(sample, "2026-11-05")) == 1         # single day
assert make_bar(50, 100, 10) == "#####" and make_bar(1, 1000, 10) == "#"

print("All tests passed!")
