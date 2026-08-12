class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("残高不足です")
        self.balance -= amount

a = Account("さとう", 1000)
a.balance = -5000
print(a.balance)
