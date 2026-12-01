from main import calculate_category_totals
test = calculate_category_totals(["food", "transport", "food"], [3.5, 3.0, 2.0])
assert test == {"food": 5.5, "transport": 3.0}
no_expense_check = calculate_category_totals([], [])
assert no_expense_check == {}