import json

data = {"name": "さとう", "age": 28}

print(json.dumps(data))
print(json.dumps(data, ensure_ascii=False))
