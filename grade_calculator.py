

print("Student Grade Calculator")

try:
    grade1 = float(input("Enter first grade: "))
    grade2 = float(input("Enter second grade: "))
    grade3 = float(input("Enter third grade: "))

    if all(0 <= grade <= 100 for grade in [grade1, grade2, grade3]):
        average = (grade1 + grade2 + grade3) / 3

        print(f"Average grade: {average:.2f}%")

        if average >= 64:
            print("Status: Pass")
        else:
            print("Status: Fail")

    else:
        print("Grades must be between 0 and 100.")

except ValueError:
    print("Invalid input. Please enter numbers only.")
