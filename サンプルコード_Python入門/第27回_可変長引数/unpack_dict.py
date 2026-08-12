def introduce(name, age):
    print(f"{name}さん {age}歳")


data = {"name": "すずき", "age": 40}

introduce(**data)
