class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(f"{field}: {message}")
        self.field = field


try:
    raise ValidationError("email", "形式が不正です")
except ValidationError as e:
    print(e)
    print(e.field)
