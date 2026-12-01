# Expense Tracker

A command-line Python program that records your expenses, shows totals per category and overall, and gives a monthly overview. Expenses are saved to a CSV file, so they are still there the next time the user starts it.

## Features
- Add expenses with a description, category and amount (today's date is added automatically)
- See totals per category, all expenses and the overall total
- View the expenses and total for a chosen month
- Asks again after an invalid amount (not numbers, negative numbers) or month
- Skips damaged lines in the CSV file with a warning (removed on the next save)

## How to run
You need Python 3. No extra packages are required.

```
git clone https://github.com/davonchung2005-del/expense-tracker.git
cd expense-tracker
python3 main.py
```

## How to run the tests
The tests check that the totals per category are calculated correctly, both for several expenses and when there are no expenses yet.

```
python3 test_main.py
```

If nothing is printed, all tests passed. If a test fails, Python shows an `AssertionError` with the line number.

## Example
```
What did you buy? (stop to quit) coffee
Which category? food
How much did it cost? 3.5
What did you buy? (stop to quit) bus ticket
Which category? transport
How much did it cost? 3
What did you buy? (stop to quit) stop
Totals per category:
food: 3.50 €
transport: 3.00 €
Your expenses:
2026-11-30 coffee (food): 3.50 €
2026-11-30 bus ticket (transport): 3.00 €
Total: 6.50 €
Enter a month (YYYY-MM) for a monthly overview or 'stop' to exit: stop
```

## What I learned
- Splitting a script into functions with parameters and return values
- Saving and loading data with the `csv` module
- Handling wrong input with `try`/`except`
- Using Git and GitHub to commit changes step by step
- Writing simple tests with `assert`, including an edge case

## Known limitations
- Zero or negative amounts written directly in expenses.csv still load
- Dates in the CSV file are not checked when loading
- Expenses cannot be edited or deleted from the program

