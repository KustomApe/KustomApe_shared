import random

MAX_TRIES = 5

answer = random.randint(1, 100)
count = 0

print("1〜100の数字を当ててください。")
print(f"チャンスは{MAX_TRIES}回です。")

while count < MAX_TRIES:
    value = input(f"[{count + 1}/{MAX_TRIES}] 数字を入力：")

    if not value.isdigit():
        print("1〜100の半角数字を入力してください。")
        continue

    guess = int(value)

    if not 1 <= guess <= 100:
        print("1〜100の範囲で入力してください。")
        continue

    count += 1

    if guess == answer:
        print(f"正解です！ {count}回で当たりました。")
        break

    if guess < answer:
        print("もっと大きい数字です。")
    else:
        print("もっと小さい数字です。")
else:
    print(f"残念、時間切れです。答えは{answer}でした。")
