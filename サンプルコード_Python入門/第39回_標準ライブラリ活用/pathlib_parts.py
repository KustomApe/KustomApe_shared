from pathlib import Path

p = Path("data") / "sales.csv"

print(p.name)
print(p.stem)
print(p.suffix)
print(p.parent)
