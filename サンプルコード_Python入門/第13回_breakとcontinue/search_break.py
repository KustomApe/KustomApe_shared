users = ["さとう", "たなか", "すずき"]
target = "たなか"

for user in users:
    print(f"{user}を確認中")
    if user == target:
        print(f"{target}が見つかりました")
        break
