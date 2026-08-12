def find(name: str) -> str | None:
    if name == "さとう":
        return "見つかりました"
    return None


print(find("さとう"))
print(find("たなか"))
