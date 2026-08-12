def calc(price, tax_rate=0.1, discount=0):
    return int((price - discount) * (1 + tax_rate))


print(calc(1000, discount=200))
print(calc(price=1000, discount=200, tax_rate=0.08))
