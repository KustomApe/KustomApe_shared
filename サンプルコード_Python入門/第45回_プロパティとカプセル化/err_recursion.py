class Bad:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self.value    # ← _value ではない

b = Bad(1)
print(b.value)
