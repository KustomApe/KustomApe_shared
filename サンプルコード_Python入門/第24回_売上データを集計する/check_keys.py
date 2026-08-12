sales = [{"product": "マウス"}, {"product": "マウス "}]

print(sorted(set(row["product"] for row in sales)))
