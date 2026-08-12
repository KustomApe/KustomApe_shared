def check_entry(age, has_ticket):
    if age < 18:
        return "入場できません"
    if not has_ticket:
        return "チケットを購入してください"
    return "入場できます"


print(check_entry(20, True))
print(check_entry(15, True))
