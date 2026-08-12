class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def show(self):
        print(f"現在の値: {self.count}")


c1 = Counter()
c1.increment()
c1.increment()
c1.show()

c2 = Counter()
c2.show()
