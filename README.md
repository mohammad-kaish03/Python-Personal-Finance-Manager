# 🎯 Personal Finance Manager (Python OOP)

A modular command-line application built during my internship to track and analyze personal expenses.

## 🚀 Key Features
- **Object-Oriented Design:** Data encapsulated in an `Expense` class.
- **Data Persistence:** Automatic CSV storage in a dedicated `data/` folder.
- **Reporting:** Monthly analysis and category-wise spending breakdown.
- **Robustness:** Built-in error handling for invalid dates and amounts.
- **Data Safety:** Backup and Restore functionality included.

## 📂 Project Structure
```text
internship/month 1/
├── main.py              # Application Entry Point
├── src/                 # Source Code Modules
│   ├── expense.py       # Expense Class
│   ├── file_manager.py  # CSV Operations
│   ├── reports.py       # Analysis Logic
│   └── utils.py         # Validations
├── data/                # Data Persistence Folder
│   └── expenses.csv     # User Data
└── README.md            # Documentation