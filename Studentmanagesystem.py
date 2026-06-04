import csv
import os

FILE_NAME = "students.csv"

# File creation
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll No", "Name", "Age", "Course"])

# 1. Add Student
def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, age, course])
    print("Student added successfully!\n")

# 2. Update Student
def update_student():
    roll = input("Enter Roll No to update: ")
    rows = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    for i in range(1, len(rows)):
        if rows[i][0] == roll:
            rows[i][1] = input("Enter new Name: ")
            rows[i][2] = input("Enter new Age: ")
            rows[i][3] = input("Enter new Course: ")
            found = True
            break

    if found:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print("Student updated successfully!\n")
    else:
        print("Roll No not found!\n")

# 3. Delete Student
def delete_student():
    roll = input("Enter Roll No to delete: ")
    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    new_rows = [rows[0]] + [row for row in rows[1:] if row[0]!= roll]

    if len(new_rows) < len(rows):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(new_rows)
        print("Student deleted successfully!\n")
    else:
        print("Roll No not found!\n")

# 4. Display All Students
def display_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))
    print()

# Main Menu
def main():
    create_file() # File creation from start
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            update_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Exiting... Data saved in students.csv")
            break
        else:
            print("Invalid choice!\n")

if __name__ == "__main__":
    main()