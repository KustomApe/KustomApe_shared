import json

with open("user.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(type(loaded))
print(loaded["name"])
print(loaded["tags"][0])
