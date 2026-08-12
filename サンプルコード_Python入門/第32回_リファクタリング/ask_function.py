MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_TRIES = 5


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


def ask_number(attempt: int) -> int:
    """妥当な数字が入力されるまで聞き直し、整数として返す。"""
    while True:
        value = input(f"[{attempt}/{MAX_TRIES}] 数字を入力：")
        if is_valid(value):
            return int(value)
        print(f"{MIN_NUMBER}〜{MAX_NUMBER}の半角数字を入力してください。")
