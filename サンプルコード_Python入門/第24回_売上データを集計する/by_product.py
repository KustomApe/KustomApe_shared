by_product = {}

for row in sales:
    name = row["product"]
    by_product[name] = by_product.get(name, 0) + row["amount"]

print(by_product)
