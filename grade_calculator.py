

print("Student Grade Calculator")

grade1 = float(input("Enter first grade: "))
grade2 = float(input("Enter second grade: "))
grade3 = float(input("Enter third grade: "))

average = (grade1 + grade2 + grade3) / 3

print("Average grade:", average)

if average >= 64:
    print("Status: Pass")
else:
    print("Status: Fail")
