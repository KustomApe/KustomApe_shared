users = ["さとう", "たなか", "すずき"]
target = "やまだ"

found = False

for user in users:
    if user == target:
        found = True
        break

if found:
    print(f"{target}が見つかりました")
else:
    print(f"{target}は見つかりませんでした")
