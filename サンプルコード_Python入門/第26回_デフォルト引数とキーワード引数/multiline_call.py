def create_user(name, age, city="未設定", active=True, role="member"):
    return {"name": name, "age": age, "city": city, "active": active, "role": role}


user = create_user(
    name="さとう",
    age=28,
    city="東京",
    role="admin",
)

print(user)
