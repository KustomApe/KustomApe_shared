class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, m):
        self.members.append(m)

t1 = Team("Aチーム")
t2 = Team("Bチーム")
t1.add("さとう")
print(t1.members, t2.members)
