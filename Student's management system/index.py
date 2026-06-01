# ==============================
# Student Management System
# ==============================

import os

DATA_FILE = "students.txt"

# ------------------------------
# Utility Functions
# ------------------------------

def load_students():
    students = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    student = {
                        "id": parts[0],
                        "name": parts[1],
                        "age": parts[2],
                        "course": parts[3]
                    }
                    students.append(student)
    return students


def save_students(students):
    with open(DATA_FILE, "w") as f:
        for s in students:
            f.write(f"{s['id']},{s['name']},{s['age']},{s['course']}\n")


# ------------------------------
# Student Operations
# ------------------------------

def add_student(students):
    print("\n--- Add Student ---")
    sid = input("Enter ID: ")

    for s in students:
        if s["id"] == sid:
            print("Student ID already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    save_students(students)
    print("Student added successfully!")


def view_students(students):
    print("\n--- Student List ---")
    if not students:
        print("No students found.")
        return

    print(f"{'ID':<10}{'Name':<20}{'Age':<10}{'Course'}")
    print("-" * 50)

    for s in students:
        print(f"{s['id']:<10}{s['name']:<20}{s['age']:<10}{s['course']}")


def search_student(students):
    print("\n--- Search Student ---")
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print("\nStudent Found:")
            print(f"ID     : {s['id']}")
            print(f"Name   : {s['name']}")
            print(f"Age    : {s['age']}")
            print(f"Course : {s['course']}")
            return

    print("Student not found!")


def update_student(students):
    print("\n--- Update Student ---")
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print("Leave blank to keep old value")

            name = input(f"New Name ({s['name']}): ")
            age = input(f"New Age ({s['age']}): ")
            course = input(f"New Course ({s['course']}): ")

            if name:
                s["name"] = name
            if age:
                s["age"] = age
            if course:
                s["course"] = course

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_student(students):
    print("\n--- Delete Student ---")
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# ------------------------------
# Menu System
# ------------------------------

def menu():
    print("\n========== Student Management System ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("===============================================")


def main():
    students = load_students()

    while True:
        menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Exiting program... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


# ------------------------------
# Program Entry Point
# ------------------------------

if __name__ == "__main__":
    main()
