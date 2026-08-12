import json

original = {1: "a"}
text = json.dumps(original)
restored = json.loads(text)

print(text)
print(restored)
print(original == restored)
