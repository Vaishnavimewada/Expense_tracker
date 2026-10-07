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
        category = input("Enter Category: ")
        amount = float(input("Enter Amount: "))
        date = input("Enter Date (YYYY-MM-DD): ")

        expense = Expenses(expense_id, title, category, amount, date)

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
                f"Category: {expense.category}, "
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
                print(f"Category: {expense.category}")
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
                expense_id, title, category, amount, date = row
                expense = Expenses(expense_id, title, category, float(amount), date)
                self.expenses.append(expense)

    def save_expenses(self):
        with open(self.file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            for expense in self.expenses:
                writer.writerow([expense.expense_id, expense.title, expense.category, expense.amount, expense.date])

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
        data = {
            "Category": [expense.category for expense in self.expenses],
            "Amount": [expense.amount for expense in self.expenses]
        }
        df = pd.DataFrame(data)
        category_expenses = df.groupby("Category")["Amount"].sum()
        print("\n----- CATEGORY WISE EXPENSES -----")
        print(category_expenses)

    def Edit_expense(self):
        expense_id = input("Enter Expense ID to edit: ")

        for expense in self.expenses:
            if expense.expense_id == expense_id:
                print("\nExpense Found")
                print(f"ID: {expense.expense_id}")
                print(f"Title: {expense.title}")
                print(f"Category: {expense.category}")
                print(f"Amount: {expense.amount}")
                print(f"Date: {expense.date}")

                # Get new values from user
                new_title = input("Enter new Title (leave blank to keep current): ")
                new_category = input("Enter new Category (leave blank to keep current): ")
                new_amount = input("Enter new Amount (leave blank to keep current): ")
                new_date = input("Enter new Date (YYYY-MM-DD) (leave blank to keep current): ")

                # Update values if provided
                if new_title:
                    expense.title = new_title
                if new_category:
                    expense.category = new_category
                if new_amount:
                    expense.amount = float(new_amount)
                if new_date:
                    expense.date = new_date

                print("Expense updated successfully!")
                return

        print("Expense not found!")

    def report(self):
            if len(self.expenses) == 0:
                print("No expenses found!")
                return
        
            data = {
                "Expense ID": [expense.expense_id for expense in self.expenses],
                "Title": [expense.title for expense in self.expenses],
                "Category": [expense.category for expense in self.expenses],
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

    def filter_by_category(self):
        category = input("Enter Category to filter: ")
        filtered_expenses = [expense for expense in self.expenses if expense.category.lower() == category.lower()]

        if len(filtered_expenses) == 0:
            print("No expenses found for this category!")
            return

        print(f"\n----- EXPENSES IN CATEGORY: {category} -----")
        for expense in filtered_expenses:
            print(
                f"ID: {expense.expense_id}, "
                f"Title: {expense.title}, "
                f"Category: {expense.category}, "
                f"Amount: {expense.amount}, "
                f"Date: {expense.date}"
            )

    def filter_by_date(self):
        start_date = input("Enter Start Date (YYYY-MM-DD): ")
        end_date = input("Enter End Date (YYYY-MM-DD): ")

        filtered_expenses = [expense for expense in self.expenses if start_date <= expense.date <= end_date]

        if len(filtered_expenses) == 0:
            print("No expenses found in this date range!")
            return

        print(f"\n----- EXPENSES FROM {start_date} TO {end_date} -----")
        for expense in filtered_expenses:
            print(
                f"ID: {expense.expense_id}, "
                f"Title: {expense.title}, "
                f"Category: {expense.category}, "
                f"Amount: {expense.amount}, "
                f"Date: {expense.date}"
            )

    def filter_by_amount(self):
        min_amount = float(input("Enter Minimum Amount: "))
        max_amount = float(input("Enter Maximum Amount: "))

        filtered_expenses = [expense for expense in self.expenses if min_amount <= expense.amount <= max_amount]

        if len(filtered_expenses) == 0:
            print("No expenses found in this amount range!")
            return

        print(f"\n----- EXPENSES FROM {min_amount} TO {max_amount} -----")
        for expense in filtered_expenses:
            print(
                f"ID: {expense.expense_id}, "
                f"Title: {expense.title}, "
                f"Category: {expense.category}, "
                f"Amount: {expense.amount}, "
                f"Date: {expense.date}"
            )

    def monthly_summary(self):
        data = {
            "Date": [expense.date for expense in self.expenses],
            "Amount": [expense.amount for expense in self.expenses]
        }
        df = pd.DataFrame(data)
        df["Month"] = df["Date"].str[:7]
        monthly_expenses = df.groupby("Month")["Amount"].sum()
        print("\n----- MONTHLY EXPENSE SUMMARY -----")
        print(monthly_expenses)

    def top_expenses(self, n=5):
        data = {
            "Expense ID": [expense.expense_id for expense in self.expenses],
            "Title": [expense.title for expense in self.expenses],
            "Category": [expense.category for expense in self.expenses],
            "Amount": [expense.amount for expense in self.expenses],
            "Date": [expense.date for expense in self.expenses]
        }
        df = pd.DataFrame(data)
        top_expenses = df.nlargest(n, "Amount")
        print(f"\n----- TOP {n} EXPENSES -----")
        print(top_expenses)

    def highest_expense_details(self):
        if not self.expenses:
            print("No expenses found!")
            return

        highest_expense = max(self.expenses, key=lambda expense: expense.amount)
        print("\n----- HIGHEST EXPENSE DETAILS -----")
        print(f"ID: {highest_expense.expense_id}")
        print(f"Title: {highest_expense.title}")
        print(f"Category: {highest_expense.category}")
        print(f"Amount: {highest_expense.amount}")
        print(f"Date: {highest_expense.date}")

    def lowest_expense_details(self):
        if not self.expenses:
            print("No expenses found!")
            return

        lowest_expense = min(self.expenses, key=lambda expense: expense.amount)
        print("\n----- LOWEST EXPENSE DETAILS -----")
        print(f"ID: {lowest_expense.expense_id}")
        print(f"Title: {lowest_expense.title}")
        print(f"Category: {lowest_expense.category}")
        print(f"Amount: {lowest_expense.amount}")
        print(f"Date: {lowest_expense.date}")

    def category_wise_expense_chart(self):
        import matplotlib.pyplot as plt

        data = {
            "Category": [expense.category for expense in self.expenses],
            "Amount": [expense.amount for expense in self.expenses]
        }
        df = pd.DataFrame(data)
        category_expenses = df.groupby("Category")["Amount"].sum()

        plt.figure(figsize=(10, 6))
        category_expenses.plot(kind='bar', color='skyblue')
        plt.title('Category-wise Expenses')
        plt.xlabel('Category')
        plt.ylabel('Total Amount')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def monthly_expense_chart(self):
        import matplotlib.pyplot as plt

        data = {
            "Date": [expense.date for expense in self.expenses],
            "Amount": [expense.amount for expense in self.expenses]
        }
        df = pd.DataFrame(data)
        df["Month"] = df["Date"].str[:7]
        monthly_expenses = df.groupby("Month")["Amount"].sum()

        plt.figure(figsize=(10, 6))
        monthly_expenses.plot(kind='line', marker='o', color='orange')
        plt.title('Monthly Expenses')
        plt.xlabel('Month')
        plt.ylabel('Total Amount')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

        