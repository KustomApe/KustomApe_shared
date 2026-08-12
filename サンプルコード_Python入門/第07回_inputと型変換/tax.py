name = input("お名前：")
price = int(input("税抜価格（円）："))

tax_included = int(price * 1.1)

print(f"{name}さん、税込価格は{tax_included:,}円です")
