import json
import os
from student_database import database
from student_dashboard import student_dashboard
if os.path.exists("student.json"):
    with open("student.json", "r") as file:
        student = json.load(file)
else:
    n = int(input("Enter the number of Students: "))
    student = database(n)
while True:
    print("\n1. Register Students")
    print("2. View Student Reports")
    print("3. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        n = int(input("Enter the number of Students: "))
        student = database(n)
    elif choice == 2:
        n = int(input("Enter the number of students to view: "))
        for i in range(n):
            student_dashboard(student)
    elif choice == 3:
        print("Exiting successfully")
        break
    else:
        print("Invalid choice")