def student_grade_calculator():
    subjects = 5
    marks = []
    for i in range(subjects):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i+1} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Please enter a valid number between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    total = sum(marks)
    percentage = total / subjects
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    else:
        grade = "Fail"
    
    print(f"Total Marks: {total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

student_grade_calculator()