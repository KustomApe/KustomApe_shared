import random

while True:
    answer = random.randint(1, 100)
    guess = int(input("数字を入力："))
    if guess == answer:
        break
    print("違います")
