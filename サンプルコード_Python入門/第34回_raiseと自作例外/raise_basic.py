def set_age(age):
    if age < 0:
        raise ValueError("年齢に負の数は指定できません")
    return age


print(set_age(20))
