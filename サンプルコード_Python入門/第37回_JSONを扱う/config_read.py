import json


def load_config(path="config.json"):
    """設定ファイルを読み込む。無ければ既定値を返す。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"debug": False, "max_retry": 1}


config = load_config()

print(config["debug"])
print(config.get("timeout", 30))
