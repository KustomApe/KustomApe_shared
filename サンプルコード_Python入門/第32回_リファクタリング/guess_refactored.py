import random

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_TRIES = 5


def generate_answer() -> int:
    """1〜100の答えをランダムに決めて返す。"""
    return random.randint(MIN_NUMBER, MAX_NUMBER)


def is_valid(value: str) -> bool:
    """入力文字列が1〜100の整数として妥当かを判定する。"""
    if not value.isdigit():
        return False
    return MIN_NUMBER <= int(value) <= MAX_NUMBER


def ask_number(attempt: int) -> int:
    """妥当な数字が入力されるまで聞き直し、整数として返す。"""
    while True:
        value = input(f"[{attempt}/{MAX_TRIES}] 数字を入力：")
        if is_valid(value):
            return int(value)
        print(f"{MIN_NUMBER}〜{MAX_NUMBER}の半角数字を入力してください。")


def judge(guess: int, answer: int) -> str:
    """入力と答えを比較し、'correct' / 'low' / 'high' を返す。"""
    if guess == answer:
        return "correct"
    if guess < answer:
        return "low"
    return "high"


def show_hint(result: str) -> None:
    """判定結果に応じたヒントを表示する。"""
    if result == "low":
        print("もっと大きい数字です。")
    else:
        print("もっと小さい数字です。")


def play() -> None:
    """ゲームを1回分進行する。"""
    answer = generate_answer()

    print(f"{MIN_NUMBER}〜{MAX_NUMBER}の数字を当ててください。")
    print(f"チャンスは{MAX_TRIES}回です。")

    for attempt in range(1, MAX_TRIES + 1):
        guess = ask_number(attempt)
        result = judge(guess, answer)

        if result == "correct":
            print(f"正解です！ {attempt}回で当たりました。")
            return

        show_hint(result)

    print(f"残念、時間切れです。答えは{answer}でした。")


def main() -> None:
    play()


if __name__ == "__main__":
    main()
