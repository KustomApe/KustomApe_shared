class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}（{self.price:,}円）"

p = Product("マウス", 1980)
print(p)
print(str(p))
print(f"商品は{p}です")
