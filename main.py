from model import Expense, ExpenseManager
from service import *

manager = ExpenseManager()
manager.expenses = load_data()

while True:
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. Total Expense")
    print("7. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            exp_id = int(input("Enter ID: "))
            title = input("Enter title: ").strip()

            if title == "":
                print("❌ Title cannot be empty")
                continue

            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("❌ Amount must be greater than 0")
                continue

            category = input("Enter category: ")

            expense = Expense(exp_id, title, amount, category)
            manager.add_expense(expense)

        elif choice == 2:
            view_expenses(manager.expenses)

        elif choice == 3:
            exp_id = int(input("Enter ID to search: "))
            search_expense(manager.expenses, exp_id)

        elif choice == 4:
            exp_id = int(input("Enter ID to update: "))
            update_expense(manager.expenses, exp_id)

        elif choice == 5:
            exp_id = int(input("Enter ID to delete: "))
            delete_expense(manager.expenses, exp_id)

        elif choice == 6:
            total_expense(manager.expenses)

        elif choice == 7:
            save_data(manager.expenses)
            print("💾 Data Saved. Exiting...")
            break

        else:
            print("❌ Invalid Choice")

    except ValueError:
        print("❌ Please enter valid numbers only")
    except Exception as e:
        print("❌ Error:", e)