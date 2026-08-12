class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

a = Account("さとう", 1000)
print(a._balance)
