from datetime import date 
from datetime import datetime
import csv

#One list per piece of information; same index = same expense


#Load saved expenses (skip if the file doesn't exist yet)
def load_expenses():
    descriptions = []
    amounts = []
    categories = []
    dates = []
    try:
        with open("expenses.csv", "r", newline="") as file:
            reader = csv.reader(file)
            for parts in reader:
                if len(parts) != 4:
                    print("Warning: broken line skipped, it will be removed when saving:", parts)
                    continue
                try:
                    amount = float(parts[2])
                except ValueError:
                    print("Warning: line will be deleted when saving:", parts)
                    continue
                amounts.append(amount)
                descriptions.append(parts[0])
                categories.append(parts[1])
                dates.append(parts[3])
    except FileNotFoundError:
        pass
    return descriptions, amounts, categories, dates


#Ask for new expenses until the user types "stop"
def add_expenses(descriptions, amounts, categories, dates):
    while True:
        description = input("What did you buy? (stop to quit) ").lower().strip()
        if description == "stop":
            break
        category = input("Which category? ").lower().strip()

        while True:
            try:
                amount = float(input("How much did it cost? "))
                if amount <= 0:
                    print("The amount is invalid")
                else:
                    break
            except ValueError:
                print("The amount is invalid")
        descriptions.append(description)
        categories.append(category)
        amounts.append(amount)
        dates.append(str(date.today()))


#Save all expenses (overwrites the file)
def save_expenses(descriptions, categories, amounts, dates):
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)
        for i in range(len(descriptions)):
            writer.writerow([descriptions[i], categories[i], amounts[i], dates[i]])

#Create a dictionary of 0 for each category
def calculate_category_totals(categories, amounts):
    totals = {}
    for category in categories:
        if not category in totals:
            totals[category] = 0
     #Add each amount to its category
    for i in range(len(categories)):
        totals[categories[i]] += amounts[i]
    return totals

def show_category_totals(categories, amounts):
    #Show totals per category
    print("Totals per category:")
    totals = calculate_category_totals(categories, amounts)
    for category in totals:
        print(f"{category}: {totals[category]:.2f} €")

#Show every expense and the overall total
def show_all_expenses(dates, descriptions, categories, amounts):
    print("Your expenses:")
    for i in range(len(descriptions)):
        print(f"{dates[i]} {descriptions[i]} ({categories[i]}): {amounts[i]:.2f} €")

    print(f"Total: {sum(amounts):.2f} €")

def calculate_monthly_total(dates, amounts, month):
    total = 0
    for i in range(len(dates)):
        if dates[i][0:7] == month:
            total += amounts[i]
    return total

#Monthly overview
def show_monthly_overview(dates, descriptions, categories, amounts):
    while True:
        month = input("Enter a month (YYYY-MM) for a monthly overview or 'stop' to exit: ").strip().lower()
        if month == "stop":
            break
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("invalid")
            continue
        if len(month) != 7:
            print("invalid")
            continue

        for i in range(len(dates)):
            if dates[i][0:7] == month:
                print(f"{dates[i]} {descriptions[i]} ({categories[i]}): {amounts[i]:.2f} €")

        total = calculate_monthly_total(dates, amounts, month)
        print(f"Total: {total:.2f} €")

if __name__ == "__main__":
    descriptions, amounts, categories, dates = load_expenses()
    add_expenses(descriptions, amounts, categories, dates)
    save_expenses(descriptions, categories, amounts, dates)
    show_category_totals(categories, amounts)
    show_all_expenses(dates, descriptions, categories, amounts)
    show_monthly_overview(dates, descriptions, categories, amounts)