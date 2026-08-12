def load_config():
    try:
        int("abc")
    except ValueError as e:
        raise RuntimeError("設定の読み込みに失敗") from e


try:
    load_config()
except RuntimeError as e:
    print(e)
    print(f"原因: {e.__cause__}")
