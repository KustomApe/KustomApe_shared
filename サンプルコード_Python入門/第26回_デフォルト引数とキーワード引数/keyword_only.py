def show(message, *, verbose=False):
    if verbose:
        print(f"[詳細] {message}")
    else:
        print(message)


show("テスト")
show("テスト", verbose=True)
