def calc(price, tax_rate=0.1, discount=0):
    return int((price - discount) * (1 + tax_rate))


print(calc(1000))
print(calc(1000, 0.08))
