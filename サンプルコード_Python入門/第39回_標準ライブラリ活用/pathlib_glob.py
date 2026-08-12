from pathlib import Path

Path("tmpdir").mkdir(exist_ok=True)
(Path("tmpdir") / "a.txt").write_text("A", encoding="utf-8")
(Path("tmpdir") / "b.txt").write_text("B", encoding="utf-8")

for path in sorted(Path("tmpdir").glob("*.txt")):
    print(path)
