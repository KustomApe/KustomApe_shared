import json

original = {"point": (1, 2)}
restored = json.loads(json.dumps(original))

print(restored)
print(type(restored["point"]))
