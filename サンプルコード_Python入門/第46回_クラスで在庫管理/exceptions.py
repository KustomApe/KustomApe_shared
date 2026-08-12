class InventoryError(Exception):
    """在庫管理で起きるエラーの共通の親。"""


class OutOfStockError(InventoryError):
    """在庫が足りないときに送出する。"""


class ProductNotFoundError(InventoryError):
    """商品が登録されていないときに送出する。"""
