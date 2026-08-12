def calc_price(price: int, discount: int = 0, tax_rate: float = 0.1) -> int:
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000))
