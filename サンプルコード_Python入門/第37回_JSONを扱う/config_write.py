import json

config = {
    "debug": True,
    "max_retry": 3,
    "endpoint": "https://example.com/api",
    "targets": ["sales", "users"],
}

with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

with open("config.json", "r", encoding="utf-8") as f:
    print(f.read())
