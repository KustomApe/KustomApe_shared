import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    print(len(list(reader)))
    print(len(list(reader)))
