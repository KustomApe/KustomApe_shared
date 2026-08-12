def load_config():
    try:
        return int("abc")
    except ValueError as e:
        print(f"設定の読み込みに失敗: {e}")
        return None


print(load_config())
