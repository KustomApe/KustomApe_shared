class Product:
    tax_rate = 0.1

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_tax(self):
        return int(self.price * (1 + Product.tax_rate))

p = Product("マウス", 1980)
print(p.price_with_tax())
