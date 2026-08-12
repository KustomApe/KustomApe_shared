import csv

by_product = {"ノートPC": 384000, "マウス": 32000}

with open("out.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["商品", "売上"])

    for name, amount in by_product.items():
        writer.writerow([name, amount])

with open("out.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read())
