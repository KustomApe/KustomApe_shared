def check(age):
    if age < 0:
        ValueError("負の数です")
    return age


print(check(-1))
