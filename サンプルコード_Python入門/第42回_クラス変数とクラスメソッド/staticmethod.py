class Validator:
    @staticmethod
    def is_valid_email(s):
        return "@" in s

print(Validator.is_valid_email("taro@example.com"))
print(Validator.is_valid_email("example.com"))
