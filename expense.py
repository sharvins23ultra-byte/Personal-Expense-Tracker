class Expense:

    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def validate(self):
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero")

        if not self.category.strip():
            raise ValueError("Category cannot be empty")

        if not self.date.strip():
            raise ValueError("Date cannot be empty")

        return True

    def display(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }