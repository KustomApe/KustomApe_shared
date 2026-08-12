def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("残高不足")
    if amount <= 0:
        raise ValueError("金額が不正")
    return balance - amount


try:
    withdraw(1000, 5000)
except ValueError as e:
    print(f"何かの値が不正: {e}")
