class Bad:
    def __len__(self):
        return -1

print(len(Bad()))
