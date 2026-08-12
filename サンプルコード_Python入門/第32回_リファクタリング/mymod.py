print("モジュールが読み込まれた")


def hello():
    print("こんにちは")


print(f"__name__ = {__name__}")

if __name__ == "__main__":
    print("直接実行された")
