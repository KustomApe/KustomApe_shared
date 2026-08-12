class Order:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

    @property
    def total(self):
        return self.price * self.quantity

o = Order(1980, 3)
print(o.total)
o.quantity = 5
print(o.total)
