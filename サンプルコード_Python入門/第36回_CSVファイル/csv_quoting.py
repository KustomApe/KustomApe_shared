import csv

with open("q.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["説明", "値"])
    writer.writerow(["カンマ, を含む", 100])

with open("q.csv", "r", encoding="utf-8", newline="") as f:
    print(repr(f.read()))
