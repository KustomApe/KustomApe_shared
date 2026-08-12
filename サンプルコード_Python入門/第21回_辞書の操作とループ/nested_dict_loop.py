students = {
    "さとう": {"math": 80, "english": 70},
}

for name, subjects in students.items():
    for subject, score in subjects.items():
        print(f"{name} {subject} {score}")
