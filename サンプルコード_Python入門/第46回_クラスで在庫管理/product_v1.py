class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self.stock}個）"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price}, stock={self.stock})"

    @property
    def stock_value(self):
        return self.price * self.stock

p = Product("マウス", 1980, 5)
print(p)
print(repr(p))
print(p.stock_value)
