from pathlib import Path

Path("tmpdir").mkdir(exist_ok=True)

target = Path("tmpdir") / "memo.txt"
target.write_text("メモの内容", encoding="utf-8")

print(target.exists())
print(target.is_dir())
print(target.read_text(encoding="utf-8"))
