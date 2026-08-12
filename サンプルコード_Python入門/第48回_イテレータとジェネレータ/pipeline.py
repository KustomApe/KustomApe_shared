import collections


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def only_500(lines):
    for line in lines:
        if line.endswith("500"):
            yield line


def take_path(lines):
    for line in lines:
        yield line.split(" ")[3]


counter = collections.Counter(take_path(only_500(read_lines("access.log"))))
print(counter.most_common(3))
