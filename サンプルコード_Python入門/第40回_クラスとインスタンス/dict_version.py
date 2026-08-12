user = {"name": "さとう", "email": "taro@example.com"}


def format_user(u):
    return f"{u['name']} <{u['email']}>"


print(format_user(user))
