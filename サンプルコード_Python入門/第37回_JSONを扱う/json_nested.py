import json

text = """
{
  "team": "開発部",
  "members": [
    {"name": "さとう", "skills": ["python", "sql"]},
    {"name": "たなか", "skills": ["javascript"]}
  ]
}
"""

data = json.loads(text)

print(data["team"])

for member in data["members"]:
    print(f"{member['name']}: {', '.join(member['skills'])}")
