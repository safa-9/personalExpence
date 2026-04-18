def view_expenses(expenses):
    if not expenses:
        print("⚠️ No records found")
        return

    print("\n--- Expense Records ---")
    for eid, data in expenses.items():
        print(f"ID: {eid} | Title: {data['title']} | Amount: {data['amount']} | Category: {data['category']}")


def search_expense(expenses, exp_id):
    if exp_id in expenses:
        data = expenses[exp_id]
        print(f"Found: {data}")
    else:
        print("❌ Record Not Found")


def update_expense(expenses, exp_id):
    if exp_id in expenses:
        title = input("Enter new title: ")
        amount = float(input("Enter new amount: "))
        category = input("Enter new category: ")

        expenses[exp_id] = {
            "title": title,
            "amount": amount,
            "category": category
        }
        print("✅ Updated Successfully")
    else:
        print("❌ Record Not Found")


def delete_expense(expenses, exp_id):
    if exp_id in expenses:
        del expenses[exp_id]
        print("✅ Deleted Successfully")
    else:
        print("❌ Record Not Found")


def total_expense(expenses):
    total = sum(item["amount"] for item in expenses.values())
    print(f"💰 Total Expense: {total}")
    
def save_data(expenses):
    with open("data.txt", "w") as f:
        f.write(str(expenses))


def load_data():
    try:
        with open("data.txt", "r") as f:
            return eval(f.read())
    except:
        return {}