import json

data = {"name": "さとう", "age": 28, "active": True, "note": None}

text = json.dumps(data)

print(text)
print(type(text))
