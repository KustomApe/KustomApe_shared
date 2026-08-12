import csv

with open("sales.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("ヘッダー:", header)

    for row in reader:
        print(row[1], row[2])
