class Seat:
    capacity = 3
    reserved = 0

    def __init__(self, owner):
        if Seat.is_full():
            raise ValueError("満席です")
        self.owner = owner
        Seat.reserved += 1

    @classmethod
    def is_full(cls):
        return cls.reserved >= cls.capacity

    @classmethod
    def remaining(cls):
        return cls.capacity - cls.reserved

for name in ["さとう", "たなか", "すずき"]:
    Seat(name)
    print(f"{name} を予約しました（残り{Seat.remaining()}席）")

try:
    Seat("やまだ")
except ValueError as e:
    print(f"エラー: {e}")
