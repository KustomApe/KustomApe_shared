def process():
    print("処理を開始")
    try:
        int("abc")
    except ValueError:
        print("エラーが起きた")
    finally:
        print("後片付け（接続を閉じる、一時ファイルを消す、など）")


process()
