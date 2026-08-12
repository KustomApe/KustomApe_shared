def aggregate(rows, key_name):
    result = {}
    for row in rows:
        key = row[key_name]
        result[key] = result.get(key, 0) + row["amount"]
    return result


sales = [
    {"date": "2026-01-15", "product": "ノートPC", "amount": 256000},
    {"date": "2026-01-22", "product": "マウス", "amount": 32000},
    {"date": "2026-02-03", "product": "ノートPC", "amount": 128000},
]

print(aggregate(sales, "product"))
print(aggregate(sales, "date"))
