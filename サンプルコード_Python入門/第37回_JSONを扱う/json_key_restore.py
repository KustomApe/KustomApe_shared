import json

restored = json.loads('{"1": "a"}')
converted = {int(k): v for k, v in restored.items()}

print(converted)
