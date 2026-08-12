def log(message, *tags, level="INFO"):
    print(f"[{level}] {message} {tags}")


log("開始")
log("開始", "db", "api")
log("開始", "db", level="ERROR")
