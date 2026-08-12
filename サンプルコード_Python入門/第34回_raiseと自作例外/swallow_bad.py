def load_config():
    try:
        return int("abc")
    except Exception:
        pass


print(load_config())
