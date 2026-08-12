squares_list = [i * i for i in range(5)]
squares_gen = (i * i for i in range(5))

print(squares_list)
print(squares_gen)
print(sum(squares_gen))
print(sum(squares_gen))
