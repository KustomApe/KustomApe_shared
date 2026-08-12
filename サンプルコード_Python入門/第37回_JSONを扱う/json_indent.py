import json

data = {"name": "さとう", "tags": ["python", "django"]}

print(json.dumps(data, ensure_ascii=False))
print(json.dumps(data, ensure_ascii=False, indent=2))
