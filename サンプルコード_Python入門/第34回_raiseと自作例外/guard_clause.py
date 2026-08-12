def register(name, age, email):
    if not name:
        raise ValueError("名前は必須です")
    if age < 0:
        raise ValueError(f"年齢が不正です: {age}")
    if "@" not in email:
        raise ValueError(f"メールアドレスの形式が不正です: {email}")

    return {"name": name, "age": age, "email": email}


print(register("さとう", 28, "taro@example.com"))
