try:
    value = int("42")
except ValueError:
    print("変換失敗")
else:
    print(f"変換成功: {value}")
finally:
    print("必ず実行される")
