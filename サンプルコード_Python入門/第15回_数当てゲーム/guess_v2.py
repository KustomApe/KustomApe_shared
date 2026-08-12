import random

answer = random.randint(1, 100)

while True:
    guess = int(input("数字を入力："))

    if guess == answer:
        print("正解です")
        break
    elif guess < answer:
        print("もっと大きい数字です")
    else:
        print("もっと小さい数字です")
