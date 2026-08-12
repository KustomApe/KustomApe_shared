class Account:
    def __init__(self, balance):
        self.__balance = balance

    def show(self):
        print(self.__balance)

a = Account(1000)
a.show()
print(a.__balance)
