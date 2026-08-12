class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, n=1):
        self.value += n
        return self.value

c1 = Counter()
c2 = Counter(10)
print(c1.value, c2.value)
print(c1.add(), c2.add(5))
