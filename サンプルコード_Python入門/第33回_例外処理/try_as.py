try:
    int("abc")
except ValueError as e:
    print(f"エラー内容: {e}")
    print(type(e))
