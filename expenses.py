from matplotlib import category


class Expenses:
    def __init__(self,expense_id, title, category, amount, date):
        self.expense_id = expense_id
        self.title = title
        self.category = category
        self.amount = amount
        self.date = date