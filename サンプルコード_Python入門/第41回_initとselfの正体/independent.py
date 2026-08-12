class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        self.value += n
        return self.value

a = Counter()
b = Counter()
a.add()
a.add()
print(a.value, b.value)
