import json
import os



def save_students(students):
    with open("students.json", "w") as f:
        json.dump(students, f, indent=4)

def load_students():
    if os.path.exists("students.json"):
        with open("students.json", "r") as f:
            return json.load(f)
    return []

students = load_students()

def add_student():
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")

    student = {
        "name": name,
        "age": age
    }

    students.append(student)
    save_students(students)
    print("Student Added Successfully")


def view_students():
    if len(students) == 0:
        print("No Students Found")
    else:
        for i, student in enumerate(students, start=1):
            print(f"{i}. Name: {student['name']} | Age: {student['age']}")


def search_student():
    name = input("Enter Student Name to Search: ")

    found = False

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student Found")
            print(student)
            found = True
            break

    if not found:
        print("Student Not Found")


def update_student():
    name = input("Enter Student Name to Update: ")

    for student in students:
        if student["name"].lower() == name.lower():
            new_name = input("Enter New Name: ")
            new_age = input("Enter New Age: ")

            student["name"] = new_name
            student["age"] = new_age
            save_students(students)
            print("Student Updated Successfully")
            return

    print("Student Not Found")


def delete_student():
    name = input("Enter Student Name to Delete: ")

    for student in students:
        if student["name"].lower() == name.lower():
            students.remove(student)
            save_students(students)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")


def menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


while True:
    menu()

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")