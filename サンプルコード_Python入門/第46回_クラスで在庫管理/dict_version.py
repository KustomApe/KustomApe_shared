products = [
    {"name": "マウス", "price": 1980, "stock": 5},
    {"name": "キーボード", "price": 4800, "stock": 2},
]

def ship(products, name, n):
    for p in products:
        if p["name"] == name:
            if p["stock"] < n:
                print("在庫不足")
                return
            p["stock"] -= n
            return
    print("見つかりません")

ship(products, "マウス", 3)
print(products)
