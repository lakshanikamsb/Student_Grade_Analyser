import json
def database(n):
    student = {}
    for i in range(n):
        name = input("Enter Student name: ")
        roll_no = int(input("Enter Roll number: "))
        marks = list(map(int, input("Enter Subject marks: "). split()))
        student[name] = {
            "Tamil": marks[0],
            "English": marks[1],
            "Maths": marks[2],
            "Physics": marks[3],
            "Chemistry": marks[4],
            "Computer Science": marks[5]
        }
        student[name] = {"Roll Number" : roll_no, "Marks" : marks}
    with open("student.json", "w") as file:
        json.dump(student, file)
    return student