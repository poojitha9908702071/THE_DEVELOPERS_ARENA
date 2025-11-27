students = {}

def add_student(name, grade):
    students[name] = grade

def display():
    print("\nStudent Database:")
    for name, grade in students.items():
        print(name, "→", grade)

add_student("Poojitha", "A")
add_student("Riya", "B")
display()
