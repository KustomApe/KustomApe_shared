import calculator

print([name for name in dir(calculator) if not name.startswith("_")])
