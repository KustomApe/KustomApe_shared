def get_names(users: list[dict]) -> list[str]:
    return [u["name"] for u in users]


print(get_names([{"name": "さとう"}]))
