from typing import List, Optional


def old(items: List[str]) -> Optional[str]:
    return items[0] if items else None


def new(items: list[str]) -> str | None:
    return items[0] if items else None


print(old(["a"]), new([]))
