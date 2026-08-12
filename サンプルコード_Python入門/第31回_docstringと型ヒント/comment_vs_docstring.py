def calc_tax(price: int) -> int:
    """税込価格を計算する。"""
    # 端数は切り捨て（経理部の指定による）
    return int(price * 1.1)


print(calc_tax(1005))
