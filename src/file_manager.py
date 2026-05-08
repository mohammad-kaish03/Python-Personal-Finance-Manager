import csv
import os
import shutil

CURRENT_DIR = os.getcwd() 

DATA_DIR = os.path.join(CURRENT_DIR, 'data')
DATA_FILE = os.path.join(DATA_DIR, 'expenses.csv')
BACKUP_FILE = os.path.join(DATA_DIR, 'expenses_backup.csv')

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"📁 Created folder at: {DATA_DIR}") # Debugging ke liye

def save_expenses(expenses):
    ensure_data_dir()
    try:
        with open(DATA_FILE, 'w', newline='') as file:
            fieldnames = ['Date', 'Category', 'Amount', 'Description']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for exp in expenses:
                writer.writerow(exp.to_dict())
    except Exception as e:
        print(f"❌ Error saving file: {e}")

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    
    from src.expense import Expense
    expenses = []
    try:
        with open(DATA_FILE, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(Expense(row['Amount'], row['Category'], row['Date'], row['Description']))
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return []
    return expenses

def backup_data():
    ensure_data_dir()
    if os.path.exists(DATA_FILE):
        shutil.copy(DATA_FILE, BACKUP_FILE)
        return True
    return False