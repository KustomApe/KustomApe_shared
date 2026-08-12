import csv

with open("bom.csv", "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    print(next(reader))
