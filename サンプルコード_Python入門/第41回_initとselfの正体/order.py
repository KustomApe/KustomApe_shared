class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity

    def tax(self):
        return int(self.subtotal() * 0.1)

    def total(self):
        return self.subtotal() + self.tax()

o = Order(1980, 3)
print(o.subtotal())
print(o.tax())
print(o.total())
