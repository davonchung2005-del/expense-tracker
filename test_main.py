from main import calculate_category_totals, calculate_monthly_total
test = calculate_category_totals(["food", "transport", "food"], [3.5, 3.0, 2.0])
assert test == {"food": 5.5, "transport": 3.0}
no_expense_check = calculate_category_totals([], [])
assert no_expense_check == {}

result = calculate_monthly_total(["2026-11-27", "2026-11-30", "2026-12-01"], [3.5, 7.0, 2.0], "2026-11")
assert result == 10.5