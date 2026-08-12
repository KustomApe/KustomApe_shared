import json


class InventoryError(Exception):
    """在庫管理で起きるエラーの共通の親。"""


class OutOfStockError(InventoryError):
    """在庫が足りないときに送出する。"""


class ProductNotFoundError(InventoryError):
    """商品が登録されていないときに送出する。"""


class Product:
    """商品1件を表す。在庫数の変更はメソッド経由のみ。"""

    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self._stock = stock

    def __str__(self):
        return f"{self.name}：{self.price:,}円（在庫{self._stock}個）"

    def __repr__(self):
        return (
            f"{type(self).__name__}"
            f"(name={self.name!r}, price={self.price}, stock={self._stock})"
        )

    @property
    def stock(self):
        return self._stock

    @property
    def stock_value(self):
        return self.price * self._stock

    def add_stock(self, n):
        if n <= 0:
            raise ValueError("入荷数は1以上で指定してください")
        self._stock += n

    def ship(self, n):
        if n <= 0:
            raise ValueError("出荷数は1以上で指定してください")
        if n > self._stock:
            raise OutOfStockError(
                f"{self.name}の在庫が足りません（在庫{self._stock}個・要求{n}個）"
            )
        self._stock -= n

    def to_dict(self):
        return {
            "type": type(self).__name__,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
        }


class PerishableProduct(Product):
    """賞味期限を持つ商品。"""

    def __init__(self, name, price, stock=0, expiry=""):
        super().__init__(name, price, stock)
        self.expiry = expiry

    def __str__(self):
        return f"{super().__str__()}／賞味期限 {self.expiry}"

    def to_dict(self):
        d = super().to_dict()
        d["expiry"] = self.expiry
        return d


class Inventory:
    """商品の集まりを管理する。"""

    def __init__(self):
        self._products = {}

    def __len__(self):
        return len(self._products)

    def __contains__(self, name):
        return name in self._products

    def register(self, product):
        if product.name in self._products:
            raise InventoryError(f"{product.name}は既に登録されています")
        self._products[product.name] = product

    def get(self, name):
        if name not in self._products:
            raise ProductNotFoundError(f"{name}は登録されていません")
        return self._products[name]

    def add_stock(self, name, n):
        self.get(name).add_stock(n)

    def ship(self, name, n):
        self.get(name).ship(n)

    @property
    def total_value(self):
        return sum(p.stock_value for p in self._products.values())

    def low_stock(self, threshold=3):
        return [p for p in self._products.values() if p.stock <= threshold]

    def report(self):
        lines = [
            f"登録商品数：{len(self)}件",
            f"在庫金額の合計：{self.total_value:,}円",
        ]
        for p in self._products.values():
            lines.append(f"  - {p}")
        return "\n".join(lines)

    def save(self, path):
        data = [p.to_dict() for p in self._products.values()]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path):
        inv = cls()
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for d in data:
            kind = d.pop("type", "Product")
            if kind == "PerishableProduct":
                inv.register(PerishableProduct(**d))
            else:
                inv.register(Product(**d))
        return inv
