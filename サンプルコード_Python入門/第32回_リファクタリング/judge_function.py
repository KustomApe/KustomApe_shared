def judge(guess: int, answer: int) -> str:
    """入力と答えを比較し、'correct' / 'low' / 'high' を返す。"""
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


print(judge(5, 10))
print(judge(10, 10))
print(judge(15, 10))
