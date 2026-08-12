class PerishableProduct(Product):
    def __init__(self, name, price, stock=0, expiry=""):
        super().__init__(name, price, stock)
        self.expiry = expiry

    def __str__(self):
        return f"{super().__str__()}／賞味期限 {self.expiry}"
