sales = []
total = sum(row.get("amount", 0) for row in sales)

if total > 0:
    print("構成比を計算")
else:
    print("データがありません")
