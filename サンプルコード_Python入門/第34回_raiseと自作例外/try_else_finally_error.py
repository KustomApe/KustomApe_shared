try:
    value = int("abc")
except ValueError:
    print("変換失敗")
else:
    print("ここは実行されない")
finally:
    print("失敗しても実行される")
