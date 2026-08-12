values = input("身長と体重をスペース区切りで：").split()

height = float(values[0])
weight = float(values[1])

bmi = weight / (height / 100) ** 2

print(f"BMIは{bmi:.1f}です")
