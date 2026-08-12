import json

data = {"data": {1, 2}}

print(json.dumps({"data": sorted(data["data"])}))
