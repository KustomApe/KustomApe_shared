MIN_NUMBER = 1
MAX_NUMBER = 100


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


print(is_valid("50"))
print(is_valid("abc"))
print(is_valid("200"))
print(is_valid("0"))
print(is_valid(""))
