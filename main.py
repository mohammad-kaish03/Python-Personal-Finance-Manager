from src.expense import Expense
from src.file_manager import save_expenses, load_expenses, backup_data
from src.utils import validate_date, get_float_input
from src.reports import generate_summary, generate_monthly_report, search_expenses, export_report

def main_menu():
    # Load data from CSV at startup
    expenses = load_expenses()
    
    while True:
        print("\n" + "="*42)
        print("     PERSONAL FINANCE MANAGER")
        print("="*42)
        print("\nMAIN MENU:")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Category-wise Summary")
        print("4. Generate Monthly Report")
        print("5. Search Expenses")
        print("6. Backup Data")
        print("7. Export Professional Report (.txt)")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ")

        if choice == '1':
            print("\nADD NEW EXPENSE:")
            amount = get_float_input("Enter amount: ")
            category = input("Enter category (Food/Transport/Entertainment/Shopping/Other): ")
            date = input("Enter date (YYYY-MM-DD): ")
            if not validate_date(date):
                print("❌ Invalid date. Format must be YYYY-MM-DD.")
                input("\nPress Enter to continue...")
                continue
            desc = input("Enter description: ")
            
            new_expense = Expense(amount, category, date, desc)
            expenses.append(new_expense)
            save_expenses(expenses)
            print("\n✅ Expense added successfully!")
            input("\nPress Enter to continue...")

        elif choice == '2':
            print("\n" + "-"*65)
            print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
            print("-"*65)
            for e in expenses:
                print(e)
            input("\nPress Enter to continue...")

        elif choice == '3':
            generate_summary(expenses)
            input("\nPress Enter to continue...")

        elif choice == '4':
            generate_monthly_report(expenses)
            input("\nPress Enter to continue...")

        elif choice == '5':
            search_expenses(expenses)
            input("\nPress Enter to continue...")

        elif choice == '6':
            if backup_data():
                print("✅ Backup created successfully in 'data' folder.")
            else:
                print("❌ No data found to backup.")
            input("\nPress Enter to continue...")

        elif choice == '7':
            export_report(expenses)
            input("\nPress Enter to continue...")

        elif choice == '8':
            print("Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1-8.")

if __name__ == "__main__":
    main_menu()