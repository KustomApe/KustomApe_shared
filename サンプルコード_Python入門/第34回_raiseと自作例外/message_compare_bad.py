try:
    raise ValueError("残高不足")
except ValueError as e:
    if str(e) == "残高不足":
        print("残高不足の処理")
