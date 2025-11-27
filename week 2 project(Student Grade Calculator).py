grades = []  # List to store results

name = input("Enter student name: ")
marks = float(input("Enter marks (out of 100): "))

if marks >= 90:
    grade = "A"
    comment = "Excellent! 🌟"
elif marks >= 75:
    grade = "B"
    comment = "Good job 👍"
elif marks >= 60:
    grade = "C"
    comment = "Can improve 📚"
else:
    grade = "D"
    comment = "Work harder 💪"

grades.append((name, marks, grade, comment))

print("\n--- Grade Report ---")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
print("Comments:", comment)
print("\nStored Results:", grades)
