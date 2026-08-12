import csv

with open("bom.csv", "w", encoding="utf-8-sig", newline="") as f:
    csv.writer(f).writerow(["名前", "点数"])

with open("bom.csv", "rb") as f:
    print(f.read()[:10])
