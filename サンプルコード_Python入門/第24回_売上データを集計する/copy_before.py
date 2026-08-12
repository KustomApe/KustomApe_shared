import copy

sales = [{"product": "マウス", "amount": 100}]
working = copy.deepcopy(sales)

for row in working:
    row["amount"] = 0

print(sales)
print(working)
