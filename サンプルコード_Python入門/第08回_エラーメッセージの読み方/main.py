def greet(name):
    return "こんにちは、" + name


def main():
    user = get_user()
    print(greet(user))


def get_user():
    return 123


main()
