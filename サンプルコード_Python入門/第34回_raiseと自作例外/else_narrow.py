data = {"count": "42"}

try:
    value = int(data["count"])
except (ValueError, KeyError):
    print("読み込みに失敗しました")
else:
    print(f"読み込み成功。2倍は{value * 2}です")
