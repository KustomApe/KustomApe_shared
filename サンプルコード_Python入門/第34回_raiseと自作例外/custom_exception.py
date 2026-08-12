class InsufficientBalanceError(Exception):
    """残高不足を表す例外。"""
    pass


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"残高{balance}円に対し{amount}円の出金")
    return balance - amount


print(withdraw(1000, 300))

try:
    withdraw(1000, 5000)
except InsufficientBalanceError as e:
    print(f"{type(e).__name__}: {e}")
