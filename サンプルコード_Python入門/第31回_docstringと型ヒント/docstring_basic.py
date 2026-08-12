def calc_price(price, discount=0, tax_rate=0.1):
    """税込価格を計算する。"""
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000))
