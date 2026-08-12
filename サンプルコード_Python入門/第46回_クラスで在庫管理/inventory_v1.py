class Inventory:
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
