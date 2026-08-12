def load_config():
    try:
        return int("abc")
    except ValueError:
        print("設定の読み込みに失敗（ログに記録）")
        raise


load_config()
