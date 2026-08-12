import csv

with open("space.csv", "r", encoding="utf-8", newline="") as f:
    rows = [{k.strip(): v.strip() for k, v in row.items()} for row in csv.DictReader(f)]

print(rows)
