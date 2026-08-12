class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError(f"金額が不正です: {amount}")
    if amount > balance:
        raise InsufficientBalanceError(f"残高{balance}円に対し{amount}円")
    return balance - amount


for amount in [300, -100, 5000]:
    try:
        print(withdraw(1000, amount))
    except InvalidAmountError as e:
        print(f"入力エラー: {e}")
    except InsufficientBalanceError as e:
        print(f"残高不足: {e}")
