import random

MAX_TRIES = 5

answer = random.randint(1, 100)
count = 0

while count < MAX_TRIES:
    count += 1
    guess = int(input(f"[{count}/{MAX_TRIES}] 数字を入力："))

    if guess == answer:
        print(f"正解です！ {count}回で当たりました。")
        break
    elif guess < answer:
        print("もっと大きい数字です。")
    else:
        print("もっと小さい数字です。")
else:
    print(f"残念、時間切れです。答えは{answer}でした。")
