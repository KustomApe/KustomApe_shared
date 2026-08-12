from decimal import Decimal, ROUND_HALF_UP

value = Decimal("2.5")
print(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
