import statistics

print([name for name in dir(statistics) if not name.startswith("_")][:8])
