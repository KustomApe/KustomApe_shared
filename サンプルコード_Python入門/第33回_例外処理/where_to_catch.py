def to_int(value):
    """変換できなければNoneを返す。"""
    try:
        return int(value)
    except ValueError:
        return None


print(to_int("42"))
print(to_int("abc"))
