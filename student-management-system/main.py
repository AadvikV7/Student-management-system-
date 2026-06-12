import csv
import os

FILE_NAME = "students.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", "Class", "Marks"])

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    student_class = input("Enter class: ")
    marks = input("Enter marks: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, student_class, marks])

    print("Student added successfully.")

def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

def search_student():
    roll = input("Enter roll number to search: ")
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == roll:
                print("Student found:", row)
                found = True

    if not found:
        print("Student not found.")

def delete_student():
    roll = input("Enter roll number to delete: ")
    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        for row in rows:
            if row and row[0] != roll:
                writer.writerow(row)

    print("Student deleted if the roll number existed.")

def main():
    initialize_file()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
