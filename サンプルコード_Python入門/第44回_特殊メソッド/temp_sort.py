class Temp:
    def __init__(self, celsius):
        self.celsius = celsius

    def __lt__(self, other):
        return self.celsius < other.celsius

    def __repr__(self):
        return f"Temp({self.celsius})"

ts = [Temp(30), Temp(10), Temp(20)]
print(sorted(ts))
print(Temp(1) > Temp(2))
