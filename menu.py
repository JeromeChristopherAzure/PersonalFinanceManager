from src.file_manager import load_expenses, save_expenses, backup_data
from src.expense import Expense
from src.utils import validate_amount, validate_date, validate_category
from src.reports import category_summary, monthly_report

class Menu:
    def __init__(self):
        self.expenses = load_expenses()

    def add_expense(self):
        try:
            print("\nADD NEW EXPENSE:")
            amount = validate_amount(input("Enter amount: "))
            category = validate_category(input("Enter category (Food/Transport/Entertainment/Shopping/Other): "))
            date = validate_date(input("Enter date (YYYY-MM-DD): "))
            description = input("Enter description: ")

            self.expenses.append(Expense(amount, category, date, description))
            save_expenses(self.expenses)

            print("\n✅ Expense added successfully!")
        except Exception as e:
            print("❌ Error:", e)
        input("\nPress Enter to continue...")

    def view_expenses(self):
        print("\nALL EXPENSES:")
        for e in self.expenses:
            print(e)
        input("\nPress Enter to continue...")

    def view_category_summary(self):
        print("\nCATEGORY-WISE SUMMARY:")
        summary = category_summary(self.expenses)
        for cat, amt in summary.items():
            print(f"{cat}: ₹{amt:.2f}")
        input("\nPress Enter to continue...")

    def generate_monthly_report(self):
        year = input("Enter year (YYYY): ")
        month = input("Enter month (1-12): ")
        results = monthly_report(self.expenses, year, month)

        print("\nMONTHLY REPORT:")
        for e in results:
            print(e)
        input("\nPress Enter to continue...")

    def search_expenses(self):
        keyword = input("Enter keyword to search: ").lower()
        print("\nSEARCH RESULTS:")
        for e in self.expenses:
            if keyword in e.description.lower() or keyword in e.category.lower() or keyword in e.date:
                print(e)
        input("\nPress Enter to continue...")

    def backup(self):
        backup = backup_data()
        print("\nBackup created:", backup)
        input("\nPress Enter to continue...")

    def run(self):
        while True:
            print("""
==========================================
     PERSONAL FINANCE MANAGER
==========================================

MAIN MENU:
1. Add New Expense
2. View All Expenses
3. View Category-wise Summary
4. Generate Monthly Report
5. Search Expenses
6. Backup Data
7. Exit
""")
            choice = input("Enter your choice (1-7): ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.view_category_summary()
            elif choice == "4":
                self.generate_monthly_report()
            elif choice == "5":
                self.search_expenses()
            elif choice == "6":
                self.backup()
            elif choice == "7":
                print("Thank you for using Personal Finance Manager!")
                break
            else:
                print("❌ Invalid choice. Try again.")
