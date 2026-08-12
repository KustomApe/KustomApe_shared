def calc(price, tax_rate=0.1):
    return int(price * (1 + tax_rate))


print(calc(1000, tax_rate=0.08))
