import csv

with open("bad.csv", "w", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["a", "b"])
    writer.writerow(["c", "d"])

with open("bad.csv", "r", encoding="utf-8", newline="") as f:
    print(repr(f.read()))
