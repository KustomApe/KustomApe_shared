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
