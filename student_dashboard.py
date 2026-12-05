from grades import grades_student
from calculate import average_marks
def student_dashboard(student):
    name = input("Enter a Student name to view the reports: ")
    if name in student:
        print("Student name: ", name)
        print("Roll Number: ", student[name]["Roll Number"])
        subjects = ["Tamil", "English", "Maths", "Physics", "Chemistry", "Computer Science"]
        for i in range(len(subjects)):
            print(subjects[i], ":", student[name]["Marks"][i])
        average = average_marks(student[name]["Marks"])
        print("Grade: ", grades_student(average))
        if (grades_student(average) != "F"):
            print("Status: Pass")
        else:
            print("Status: Fail")
    else:
        print("Student not found")