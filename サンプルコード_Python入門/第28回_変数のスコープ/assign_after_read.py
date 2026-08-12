value = 10


def read_then_assign():
    print(value)
    value = 20


try:
    read_then_assign()
except UnboundLocalError as e:
    print("エラー:", e)
