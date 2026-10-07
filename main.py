from expense_manager import ExpenseManager

def main():
    manager = ExpenseManager()

    while True:
        print("\n----- EXPENSE TRACKER -----")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expense")
        print("5. Category-wise Expenses")
        print("6. Load Expenses from CSV")
        print("7. Delete Expense")
        print("8. Show Total Expenses")
        print("9. Generate Report")
        print("10. Edit Expense")
        print("11. Filter expenses by category")
        print("12. Filter expenses by date")
        print("13. Filter expenses by amount")
        print("14. Show Monthly Summary")
        print("15. Show Top N Expenses")
        print("16. Show Highest Expense Details")
        print("17. Show Lowest Expense Details")
        print("18. Category-wise Expense chart")
        print("19. Monthly Expense chart")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            manager.add_expense()
        elif choice == '2':
            manager.view_expenses()
        elif choice == '3':
            manager.search_expense()
        elif choice == '4':
            manager.save_expenses()
            break
        elif choice == '5':
            manager.category_wise_expenses()
        elif choice == '6':
            manager.load_expenses()
        elif choice == '7':
            manager.delete_expense()
        elif choice == '8':
            manager.total_expenses()
        elif choice == '9':
            manager.report()
        elif choice == '10':
            manager.Edit_expense()
        elif choice == '11':
            manager.filter_by_category()
        elif choice == '12':
            manager.filter_by_date()
        elif choice == '13':
            manager.filter_by_amount()
        elif choice == '14':
            manager.monthly_summary()
        elif choice == '15':
            n = int(input("Enter the number of top expenses to display: "))
            manager.top_expenses(n)
        elif choice == '16':
            manager.highest_expense_details()
        elif choice == '17':
            manager.lowest_expense_details()
        elif choice == '18':
            manager.category_wise_expense_chart()
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()