"""税込価格の計算をまとめたモジュール。"""

TAX_RATE = 0.1


def calc_tax_included(price: int) -> int:
    """税込価格を返す。"""
    return int(price * (1 + TAX_RATE))


def calc_discount(price: int, rate: float) -> int:
    """割引後の価格を返す。"""
    return int(price * (1 - rate))
