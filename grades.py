def grades_student(avg_marks):
    if avg_marks >= 90:
        grade = "O"
    elif avg_marks >= 80 and avg_marks < 90:
        grade = "A"
    elif avg_marks >= 70 and avg_marks < 80:
        grade = "B"
    elif avg_marks >= 60 and avg_marks < 70:
        grade = "C"
    elif avg_marks >= 50 and avg_marks < 60:
        grade = "D"
    else:
        grade = "F"
    return grade