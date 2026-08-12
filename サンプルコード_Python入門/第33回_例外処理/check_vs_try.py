def parse_if(value):
    if value.isdigit():
        return int(value)
    return None


def parse_try(value):
    try:
        return int(value)
    except ValueError:
        return None


print(parse_if("42"), parse_try("42"))
print(parse_if("-5"), parse_try("-5"))
print(parse_if("3.14"), parse_try("3.14"))
