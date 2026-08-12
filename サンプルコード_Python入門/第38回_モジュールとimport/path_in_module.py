from pathlib import Path

print("モジュールと同じ場所のファイルを開くには、__file__ を使う")
print(Path(__file__).name)
