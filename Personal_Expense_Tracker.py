
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

# Add Expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")

    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

    category = input("Enter category (Food/Travel/Shopping/Bills): ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    description = input("Enter description: ").strip()

    if not description:
        print("Description cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("\nExpense added successfully!")

# View All Expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        expenses = list(reader)

        if not expenses:
            print("No expenses found!")
            return

        for expense in expenses:
            print(
                expense["Date"],
                "|", expense["Category"],
                "|", expense["Description"],
                "| Rs.", expense["Amount"]
            )

# Filter Expenses by Category
def filter_expenses():
    print("\n===== FILTER EXPENSES =====")

    category = input("Enter category to filter: ").strip().lower()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        found = False

        for expense in reader:
            if expense["Category"].lower() == category:
                print(
                    expense["Date"],
                    "|", expense["Category"],
                    "|", expense["Description"],
                    "| Rs.", expense["Amount"]
                )
                found = True

        if not found:
            print("No expenses found in this category!")

# Category Summary
def category_summary():
    print("\n===== CATEGORY SUMMARY =====")

    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            if category not in summary:
                summary[category] = 0

            summary[category] += amount

    if not summary:
        print("No expenses available!")
        return

    grand_total = 0

    for category, total in summary.items():
        print(category, ": Rs.", round(total, 2))
        grand_total += total

    print("--------------------------")
    print("Total Expenses: Rs.", round(grand_total, 2))

# Main Menu
def main():

    create_file()

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()