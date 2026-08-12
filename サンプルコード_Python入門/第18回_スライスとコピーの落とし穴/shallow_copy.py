a = [1, 2, 3]

b = a.copy()
c = a[:]
d = list(a)

b.append(4)
c.append(9)
d.append(8)

print(a)
print(b, c, d)
print(a is b)
