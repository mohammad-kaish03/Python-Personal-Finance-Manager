from datetime import datetime

def validate_date(date_str):
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def get_float_input(prompt):
    while True:
        try:
            val = float(input(prompt))
            if val < 0: raise ValueError
            return val
        except ValueError:
            print("❌ Invalid amount. Please enter a positive number.")