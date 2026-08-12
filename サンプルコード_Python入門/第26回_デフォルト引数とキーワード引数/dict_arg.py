def create_user(name, age, city="未設定"):
    return {"name": name, "age": age, "city": city}


params = {"name": "さとう", "age": 28, "city": "東京"}

print(create_user(**params))
