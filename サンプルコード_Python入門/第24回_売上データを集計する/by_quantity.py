counts = {}

for row in sales:
    counts[row["product"]] = counts.get(row["product"], 0) + row["quantity"]

print(counts)
