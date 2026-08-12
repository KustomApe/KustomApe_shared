import csv

data = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
]

with open("users.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(data)

with open("users.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
