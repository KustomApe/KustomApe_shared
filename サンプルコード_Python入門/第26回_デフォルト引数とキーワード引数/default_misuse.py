def append_log(message, logs=None):
    if logs is None:
        logs = []
    logs.append(message)
    return logs


logs = append_log("1件目")
logs = append_log("2件目", logs)

print(logs)
