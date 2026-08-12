def judge(guess: int, answer: int) -> str:
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


print(judge(5, 10) == "low")
print(judge(10, 10) == "correct")
print(judge(15, 10) == "high")
