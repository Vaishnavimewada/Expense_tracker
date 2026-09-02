import csv
import os
from expenses import Expenses
import pandas as pd

class ExpenseManager:
    def __init__(self):
        self.expenses = []
        self.file_name = "expenses.csv"
        self.load_expenses()

    def add_expense(self):
        expense_id = input("Enter Expense ID: ")

        # Duplicate ID check
        for expense in self.expenses:
            if expense.expense_id == expense_id:
                print("Expense ID already exists!")
                return
        
        title = input("Enter Title: ")
        amount = float(input("Enter Amount: "))
        date = input("Enter Date (YYYY-MM-DD): ")

        expense = Expenses(expense_id, title, amount, date)

        self.expenses.append(expense)

        print("Expense added successfully!")

    def view_expenses(self):
        if len(self.expenses) == 0:
            print("No expenses found!")
            return
        print("\n----- EXPENSE LIST -----")
        for expense in self.expenses:
            print(
                f"ID: {expense.expense_id}, "
                f"Title: {expense.title}, "
                f"Amount: {expense.amount}, "
                f"Date: {expense.date}"
            )
    def search_expense(self):
        expense_id = input("Enter Expense ID to search: ")

        for expense in self.expenses:
            if expense.expense_id == expense_id:
                print("\nExpense Found")
                print(f"ID: {expense.expense_id}")
                print(f"Title: {expense.title}")
                print(f"Amount: {expense.amount}")
                print(f"Date: {expense.date}")
                return

        print("Expense not found!")

    def load_expenses(self):
        if not os.path.exists(self.file_name):
            return

        with open(self.file_name, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                expense_id, title, amount, date = row
                expense = Expenses(expense_id, title, float(amount), date)
                self.expenses.append(expense)

    def save_expenses(self):
        with open(self.file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            for expense in self.expenses:
                writer.writerow([expense.expense_id, expense.title, expense.amount, expense.date])

    def delete_expense(self):
        expense_id = input("Enter Expense ID to delete: ")

        for expense in self.expenses:
            if expense.expense_id == expense_id:
                self.expenses.remove(expense)
                print("Expense deleted successfully!")
                return

        print("Expense not found!")

    def show_total_expenses(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f"\nTotal Expenses: {total:.2f}")

    def category_wise_expenses(self):
        category_expenses = {}
        for expense in self.expenses:
            if expense.title not in category_expenses:
                category_expenses[expense.title] = 0
            category_expenses[expense.title] += expense.amount

        print("\n----- CATEGORY WISE EXPENSES -----")
        for title, amount in category_expenses.items():
            print(f"Category: {title}, Total Amount: {amount:.2f}")

    def report(self):
            if len(self.expenses) == 0:
                print("No expenses found!")
                return
        
            data = {
                "Expense ID": [expense.expense_id for expense in self.expenses],
                "Title": [expense.title for expense in self.expenses],
                "Amount": [expense.amount for expense in self.expenses],
                "Date": [expense.date for expense in self.expenses]
            }
        
            df = pd.DataFrame(data)
        
            print("\n----- EXPENSE REPORT -----")
        
            print("\nAll Expenses:")
            print(df)
        
            print("\nTotal Expense:")
            print(df["Amount"].sum())
        
            print("\nAverage Expense:")
            print(df["Amount"].mean())
        
            print("\nHighest Expense:")
            print(df["Amount"].max())
        
            print("\nLowest Expense:")
            print(df["Amount"].min())
                

    

