TAX_RATE = 0.1


def calc_tax_included(price: int) -> int:
    return int(price * (1 + TAX_RATE))


print(calc_tax_included(1000))
