class ATM:
    def __init__(self):
        self.balance = 0

    def check_balance(self):
        return self.balance

    def deposit(self, amount):
        if amount <= 0:
            return "Invalid amount"
        self.balance = self.balance + amount
        return "Deposited " + str(amount)

    def withdraw(self, amount):
        if amount <= 0:
            return "Invalid amount"
        if amount > self.balance:
            return "Insufficient balance"
        self.balance = self.balance - amount
        return "Withdrawn " + str(amount)
      
