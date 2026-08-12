age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("入場できます")
    else:
        print("チケットを購入してください")
else:
    print("入場できません")
