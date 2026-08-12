def calc_price(price, discount):
    if discount > price:
        raise ValueError(f"割引額({discount})が価格({price})を超えています")
    return price - discount


print(calc_price(1000, 200))

try:
    calc_price(1000, 2000)
except ValueError as e:
    print(e)
