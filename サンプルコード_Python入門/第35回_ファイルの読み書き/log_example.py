from datetime import datetime


def write_log(message):
    """ログファイルに1行追記する。"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


write_log("ゲームを開始しました")
write_log("3回で正解しました")

with open("app.log", "r", encoding="utf-8") as f:
    print(f.read())
