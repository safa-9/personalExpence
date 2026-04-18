class Expense:
    def __init__(self, exp_id, title, amount, category):
        self.exp_id = exp_id
        self.title = title
        self.amount = amount
        self.category = category


class ExpenseManager:
    def __init__(self):
        self.expenses = {}

    def add_expense(self, expense):
        if expense.exp_id in self.expenses:
            print("❌ Expense ID already exists!")
            return

        self.expenses[expense.exp_id] = {
            "title": expense.title,
            "amount": expense.amount,
            "category": expense.category
        }
        print("✅ Expense Added Successfully")