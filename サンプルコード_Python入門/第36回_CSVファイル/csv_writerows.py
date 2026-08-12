import csv

rows = [["A", 1], ["B", 2]]

with open("out.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

with open("out.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
