class Product:
    def __init__(self, stock):
        self.__stock = stock

class PerishableProduct(Product):
    def show(self):
        print(self.__stock)    # _PerishableProduct__stock を探してしまう
