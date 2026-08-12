try:
    int("abc")
except Exception as e:
    print(f"想定外のエラー: {type(e).__name__}: {e}")
