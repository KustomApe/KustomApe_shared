# 在庫不足だけを特別扱いしたい
try:
    inv.ship("マウス", 99)
except OutOfStockError as e:
    print(f"入荷してください: {e}")

# 在庫管理で起きたエラーなら何でもまとめて扱いたい
try:
    inv.ship("モニタ", 1)
except InventoryError as e:
    print(f"在庫管理エラー: {e}")
