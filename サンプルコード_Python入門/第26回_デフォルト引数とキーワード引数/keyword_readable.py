def create_user(name, age, city="未設定", active=True):
    return {"name": name, "age": age, "city": city, "active": active}


print(create_user("さとう", 28))
print(create_user("たなか", 35, city="大阪", active=False))
