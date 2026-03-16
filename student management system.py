students = []

# Add student
def add_student():
    name = input("Enter student name: ")

    grades = []
    n = int(input("How many subjects? "))

    for i in range(n):
        mark = float(input(f"Enter marks for subject {i+1}: "))
        grades.append(mark)

    students.append({"name": name, "grades": grades})
    print("Student added successfully!\n")


# Calculate average
def calculate_average(name):
    for student in students:
        if student["name"] == name:
            grades = student["grades"]
            avg = sum(grades) / len(grades)
            return round(avg, 2)
    return None


# Find topper
def find_top_student():
    if not students:
        print("No students available\n")
        return

    top_student = max(students, key=lambda x: sum(x["grades"]) / len(x["grades"]))
    avg = sum(top_student["grades"]) / len(top_student["grades"])

    print(f"Top Student: {top_student['name']} with average {round(avg,2)}\n")


# Display all students
def display_students():
    if not students:
        print("No students available\n")
        return

    for i, student in enumerate(students, start=1):
        avg = calculate_average(student["name"])
        print(f"{i}. {student['name']} | Average Marks: {avg}")
    print()


# Search student
def search_student():
    name = input("Enter student name to search: ")
    avg = calculate_average(name)

    if avg is None:
        print("Student not found\n")
    else:
        print(f"{name}'s Average Marks: {avg}\n")


# Delete student
def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"] == name:
            students.remove(student)
            print("Student deleted successfully\n")
            return

    print("Student not found\n")


# Main menu
while True:

    print("====== Student Grade Management System ======")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Calculate Average Marks")
    print("4. Find Top Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        name = input("Enter student name: ")
        avg = calculate_average(name)
        if avg is None:
            print("Student not found\n")
        else:
            print(f"Average Marks of {name}: {avg}\n")

    elif choice == 4:
        find_top_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        print("Exiting program...")
        break

    else:
        print("Invalid choice\n")