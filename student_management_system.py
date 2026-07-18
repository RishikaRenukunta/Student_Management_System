import json
import os

FILE_NAME = "students.txt"

students = []


# Load students from file
def load_data():
    global students

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                students = json.load(file)
            except:
                students = []


# Save students to file
def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student():
    print("\n--- Add Student ---")

    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    marks = float(input("Enter Marks: "))

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)
    save_data()

    print("Student added successfully!")


# View students
def view_students():
    print("\n--- All Students ---")

    if len(students) == 0:
        print("No students available")
        return

    for student in students:
        print("----------------------")
        print("Roll No :", student["roll_no"])
        print("Name    :", student["name"])
        print("Age     :", student["age"])
        print("Marks   :", student["marks"])


# Search student
def search_student():
    print("\n--- Search Student ---")

    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student Found")
            print(student)
            return

    print("Student not found")


# Update student
def update_student():
    print("\n--- Update Student ---")

    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Marks")

            choice = input("Enter choice: ")

            if choice == "1":
                student["name"] = input("Enter new name: ")

            elif choice == "2":
                student["age"] = input("Enter new age: ")

            elif choice == "3":
                student["marks"] = float(input("Enter new marks: "))

            else:
                print("Invalid choice")
                return

            save_data()
            print("Updated successfully!")
            return

    print("Student not found")


# Delete student
def delete_student():
    print("\n--- Delete Student ---")

    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_data()
            print("Deleted successfully!")
            return

    print("Student not found")


# Calculate average marks
def average_marks():

    if len(students) == 0:
        print("No students available")
        return

    total = 0

    for student in students:
        total += student["marks"]

    average = total / len(students)

    print("Average Marks:", average)


# Main menu
def menu():

    load_data()

    while True:

        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Exit")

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
            average_marks()

        elif choice == "7":
            print("Thank you!")
            break

        else:
            print("Invalid choice")


menu()