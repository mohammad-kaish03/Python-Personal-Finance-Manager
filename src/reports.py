import os
from datetime import datetime

def generate_summary(expenses):
    """Prints a category-wise summary to the console."""
    if not expenses:
        print("\n⚠️ No expenses found.")
        return
    
    categories = {}
    for e in expenses:
        categories[e.category] = categories.get(e.category, 0) + e.amount
    
    print("\n--- Category-wise Summary ---")
    for cat, amt in categories.items():
        print(f"📍 {cat.ljust(15)}: ₹{amt:.2f}")

def generate_monthly_report(expenses):
    """Filters and displays expenses for a specific month (Robust Logic)."""
    month_query = input("Enter month (MM) or (YYYY-MM): ").strip()
    
    if not month_query:
        print("⚠️ Input cannot be empty.")
        return

    filtered = []
    for e in expenses:
        date_str = str(e.date)
        patterns = [f"-{month_query}-", f"/{month_query}/", f"-{month_query}", f"{month_query}-"]
        if any(pat in date_str for pat in patterns) or month_query in date_str:
            filtered.append(e)

    if not filtered:
        print(f"⚠️ No records found for '{month_query}'.")
        return
    
    total = sum(e.amount for e in filtered)
    print(f"\n📅 Report for: {month_query}")
    print("-" * 65)
    print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
    print("-" * 65)
    for e in filtered:
        print(e)
    print("-" * 65)
    print(f"Total Expenditure: ₹{total:.2f}")
    print(f"Total Transactions: {len(filtered)}")

def search_expenses(expenses):
    """Searches expenses by category or description."""
    query = input("Enter search term (category or description): ").lower()
    results = [e for e in expenses if query in e.category.lower() or query in e.description.lower()]
    
    if results:
        print("\n--- Search Results ---")
        print(f"{'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Description'}")
        print("-" * 65)
        for res in results:
            print(res)
    else:
        print("No matching expenses found.")

def export_report(expenses):
    """Saves a detailed report into a text file in the 'reports' folder."""
    if not expenses:
        print("❌ No data to export.")
        return

    if not os.path.exists('reports'):
        os.makedirs('reports')

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reports/finance_report_{timestamp}.txt"

    total = sum(e.amount for e in expenses)
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("PERSONAL FINANCE REPORT\n")
        f.write("="*30 + "\n")
        f.write(f"Total Expenditure: ₹{total:.2f}\n\n")
        for e in expenses:
            f.write(f"{e.date} | {e.category} | ₹{e.amount} | {e.description}\n")
    
    print(f"✅ Professional report generated: {filename}")