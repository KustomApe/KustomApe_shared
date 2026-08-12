class A:
    def __init__(self):
        self._v = 0

    @property
    def value(self):
        return self._v

    @value.setter
    def val(self, v):    # ← 名前が value ではない
        self._v = v

a = A()
a.value = 5
