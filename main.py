
import json
import os

FILE_NAME = "expenses.json"


# Load saved expenses
def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            if isinstance(data, list):
                return data

            return []

        except (json.JSONDecodeError, OSError):
            print("Error loading expenses.")
            return []

    return []


# Save expenses
def save_expenses(expenses):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
    except OSError:
        print("Error saving expenses.")


# Add expense
def add_expense(expenses):
    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Enter a valid amount.")
        return

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


# Show expenses
def show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n----- YOUR EXPENSES -----")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['category']} - "
            f"Rs. {expense['amount']:.2f}"
        )


# Calculate total
def calculate_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    return total


# Search expense
def search_expense(expenses):
    if not expenses:
        print("No expenses found.")
        return

    category = input("Enter category to search: ").strip().lower()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print(
                f"{expense['category']} - "
                f"Rs. {expense['amount']:.2f}"
            )
            found = True

    if not found:
        print("Expense not found.")


# Delete expense
def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses(expenses)

    try:
        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)

            print(f"{removed['category']} deleted successfully!")

        else:
            print("Invalid expense number.")

    except ValueError:
        print("Enter a valid number.")


# Main menu
def main():
    expenses = load_expenses()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Calculate Total")
        print("4. Search Expense")
        print("5. Delete Expense")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Please enter a number.")
            continue

        if choice == 1:
            add_expense(expenses)

        elif choice == 2:
            show_expenses(expenses)

        elif choice == 3:
            total = calculate_total(expenses)
            print(f"Total expenses: Rs. {total:.2f}")

        elif choice == 4:
            search_expense(expenses)

        elif choice == 5:
            delete_expense(expenses)

        elif choice == 6:
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Select 1 to 6.")


if __name__ == "__main__":
    main()
