class OutOfStockError(Exception):
    pass


class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self._stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self._stock}個）"

    @property
    def stock(self):
        return self._stock

    def add_stock(self, n):
        if n <= 0:
            raise ValueError("入荷数は1以上で指定してください")
        self._stock += n

    def ship(self, n):
        if n <= 0:
            raise ValueError("出荷数は1以上で指定してください")
        if n > self._stock:
            raise OutOfStockError(
                f"{self.name}の在庫が足りません（在庫{self._stock}個・要求{n}個）"
            )
        self._stock -= n


p = Product("マウス", 1980, 5)
p.add_stock(3)
print(p)
p.ship(6)
print(p)

try:
    p.ship(10)
except OutOfStockError as e:
    print(f"OutOfStockError: {e}")

try:
    p.add_stock(0)
except ValueError as e:
    print(f"ValueError: {e}")

print(p.stock)
