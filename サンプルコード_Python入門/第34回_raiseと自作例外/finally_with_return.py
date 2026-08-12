def f():
    try:
        return "returnした"
    finally:
        print("finallyはreturnより先に実行される")


print(f())
