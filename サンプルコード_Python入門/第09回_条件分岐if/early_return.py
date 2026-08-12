def check(age, has_ticket):
    if age < 18:
        return "入場できません"
    if not has_ticket:
        return "チケットを購入してください"
    return "入場できます"


print(check(20, True))
print(check(15, True))
print(check(20, False))
