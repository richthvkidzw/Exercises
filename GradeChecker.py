grade = int(input("Enter your marks: "))

def get_grade(grade):
    if grade >= 90 and grade <= 100:
        return "A","Exceptional"

    elif grade >= 80 and grade <= 90:
        return "A","Excellent"

    elif grade >= 70 and grade <= 80:
        return "B","Very Good"

    elif grade >= 60 and grade <= 70:
        return "C","Good"

    elif grade >= 50 and grade <= 60:
        return "D","Satisfactory"

    elif grade >= 40 and grade <= 50:
        return "E","Minimum Pass"

    elif grade >= 30 and grade <= 40:
        return "F","Fail"

    else:
        return "U","Below Pass"

print(str(get_grade(grade)))