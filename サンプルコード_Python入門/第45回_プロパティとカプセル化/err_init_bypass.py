class Account:
    def __init__(self, balance=0):
        self._balance = balance    # ← setter を通っていない

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value

a = Account(-100)
print(a.balance)
