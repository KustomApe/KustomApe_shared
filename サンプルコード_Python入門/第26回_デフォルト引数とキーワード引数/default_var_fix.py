tax_rate = 0.1


def calc(price, rate=None):
    if rate is None:
        rate = tax_rate
    return int(price * (1 + rate))


print(calc(1000))

tax_rate = 0.08
print(calc(1000))
