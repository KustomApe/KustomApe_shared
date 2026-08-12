from inventory import (
    Inventory,
    Product,
    PerishableProduct,
    OutOfStockError,
    ProductNotFoundError,
)

inv = Inventory()
inv.register(Product("マウス", 1980, 5))
inv.register(Product("キーボード", 4800, 2))
inv.register(PerishableProduct("コーヒー豆", 1200, 10, expiry="2026-09-30"))

print(inv.report())
print("---")

inv.ship("マウス", 3)
inv.add_stock("キーボード", 5)
print(inv.report())
print("---")

print(len(inv), "マウス" in inv, "モニタ" in inv)
print(inv.low_stock())
print("---")

try:
    inv.ship("マウス", 99)
except OutOfStockError as e:
    print(f"OutOfStockError: {e}")

try:
    inv.ship("モニタ", 1)
except ProductNotFoundError as e:
    print(f"ProductNotFoundError: {e}")
print("---")

inv.save("stock.json")
inv2 = Inventory.load("stock.json")
print(inv2.report())
