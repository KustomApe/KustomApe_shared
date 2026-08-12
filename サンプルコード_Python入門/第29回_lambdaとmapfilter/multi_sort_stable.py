users = [
    {"name": "さとう", "city": "東京", "age": 28},
    {"name": "たなか", "city": "大阪", "age": 35},
    {"name": "すずき", "city": "東京", "age": 22},
]

result = sorted(users, key=lambda u: u["age"])
result = sorted(result, key=lambda u: u["city"], reverse=True)

print([(u["city"], u["age"]) for u in result])
