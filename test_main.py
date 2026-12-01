from main import calculate_category_totals
test = calculate_category_totals(["food", "transport", "food"], [3.5, 3.0, 2.0])
assert test == {"food": 6.0, "transport": 3.0}