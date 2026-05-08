class Expense:
    def __init__(self, amount, category, date, description):
        self.amount = float(amount)
        self.category = category
        self.date = date
        self.description = description

    def __str__(self):
        return f"{self.date} | {self.category.ljust(12)} | ₹{self.amount:>8} | {self.description}"

    def to_dict(self):
        return {
            'Date': self.date,
            'Category': self.category,
            'Amount': self.amount,
            'Description': self.description
        }