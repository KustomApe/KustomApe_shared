for row in sales:
    row["amount"] = row["unit_price"] * row["quantity"]

print(sales[0])
