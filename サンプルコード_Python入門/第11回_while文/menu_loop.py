while True:
    value = input("数字を入力（qで終了）：")

    if value == "q":
        print("終了します")
        break

    if not value.isdigit():
        print("数字を入力してください")
        continue

    print(f"入力値の2倍は{int(value) * 2}です")
