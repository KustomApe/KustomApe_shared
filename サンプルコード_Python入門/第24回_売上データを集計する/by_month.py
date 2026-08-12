by_month = {}

for row in sales:
    month = row["date"][:7]
    by_month[month] = by_month.get(month, 0) + row["amount"]

print(by_month)
