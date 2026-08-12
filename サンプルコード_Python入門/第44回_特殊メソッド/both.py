class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}（{self.price:,}円）"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r})"

p = Product("マウス", 1980)
print(p)
print(repr(p))
print([Product("A", 100), Product("B", 200)])
