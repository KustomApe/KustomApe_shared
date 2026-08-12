try:
    print("1行目")
    int("abc")
    print("3行目")
except ValueError:
    print("エラーを捕まえた")
