try:
    int("abc")
except (ValueError, TypeError):
    print("ValueErrorまたはTypeError")
