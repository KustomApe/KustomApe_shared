import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

total = 0
by_product = {}

for row in rows:
    amount = int(row["quantity"]) * int(row["price"])
    total += amount

    name = row["product"]
    by_product[name] = by_product.get(name, 0) + amount

print(f"件数：{len(rows)}件")
print(f"総売上：{total:,}円")
print(by_product)
