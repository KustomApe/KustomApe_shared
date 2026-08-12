import random

answer = random.randint(1, 100)
guess = int(input("1〜100の数字を入力："))

if guess == answer:
    print("正解です")
elif guess < answer:
    print("もっと大きい数字です")
else:
    print("もっと小さい数字です")
