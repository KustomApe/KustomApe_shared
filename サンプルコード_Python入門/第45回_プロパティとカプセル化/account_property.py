class Account:
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, int):
            raise TypeError("残高は整数で指定してください")
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value

a = Account(1000)
print(a.balance)

a.balance = 2000
print(a.balance)

try:
    a.balance = -1
except ValueError as e:
    print(f"ValueError: {e}")

try:
    a.balance = "x"
except TypeError as e:
    print(f"TypeError: {e}")

print(a.balance)
