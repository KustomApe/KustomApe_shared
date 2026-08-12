# 最初のバージョン
class Account:
    def __init__(self, balance=0):
        self.balance = balance

# あとから検証を追加したバージョン（使う側は変更不要）
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("残高を負の数にはできません")
        self._balance = value
