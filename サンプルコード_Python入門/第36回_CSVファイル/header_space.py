import csv

with open("space.csv", "w", encoding="utf-8", newline="") as f:
    f.write("name, age\n")
    f.write("さとう, 28\n")

with open("space.csv", "r", encoding="utf-8", newline="") as f:
    row = next(csv.DictReader(f))

print(row)
print(row.get("age"))
