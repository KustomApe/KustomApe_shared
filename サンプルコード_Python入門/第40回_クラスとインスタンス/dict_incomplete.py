users = [
    {"name": "さとう", "email": "taro@example.com"},
    {"name": "たなか"},
]

for u in users:
    print(u.get("email", "（未登録）"))
