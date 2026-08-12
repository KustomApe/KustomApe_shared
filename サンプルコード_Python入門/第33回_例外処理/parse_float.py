def parse_number(value):
    try:
        return float(value)
    except ValueError:
        return None


print(parse_number("3.14"))
print(parse_number("-5"))
print(parse_number("abc"))
