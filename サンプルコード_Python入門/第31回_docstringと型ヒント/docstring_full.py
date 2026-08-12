def calc_price(price, discount=0, tax_rate=0.1):
    """税込価格を計算する。

    Args:
        price: 税抜価格（円）
        discount: 割引額（円）。既定は0
        tax_rate: 消費税率。既定は0.1（10%）

    Returns:
        小数点以下を切り捨てた税込価格（円）
    """
    return int((price - discount) * (1 + tax_rate))


print(calc_price(1000, discount=200))
