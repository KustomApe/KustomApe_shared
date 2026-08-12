user = {"name": "さとう", "age": 28, "email": "taro@example.com"}

del user["age"]
print(user)

removed = user.pop("email")
print(removed)
print(user)
