import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    row = next(reader)

print(row["quantity"] * 2)
print(int(row["quantity"]) * 2)
