def calc_price(price: int, tax_rate: float = 0.08) -> int:
    """税込価格を計算する（税率10%固定）。"""
    return int(price * (1 + tax_rate))


print(calc_price(1000))
