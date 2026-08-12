import csv

with open("q.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.reader(f):
        print(row)
