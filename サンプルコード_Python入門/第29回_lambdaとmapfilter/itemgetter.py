from operator import itemgetter

users = [
    {"name": "さとう", "age": 28},
    {"name": "たなか", "age": 35},
    {"name": "すずき", "age": 22},
]

print([u["name"] for u in sorted(users, key=itemgetter("age"))])
