def set_age(age):
    if age < 0:
        raise ValueError("年齢に負の数は指定できません")
    return age


try:
    set_age(-1)
except ValueError as e:
    print(f"捕まえた: {e}")
