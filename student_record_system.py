# Student Record Management System

# List to store all students
students = []


# ---------- Function to Calculate Grade ----------
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"


# ---------- Function to Add Student ----------
def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")

    # Prevent duplicate roll numbers (Bonus feature)
    for student in students:
        if student["roll"] == roll:
            print("Roll Number already exists!")
            return

    marks = []
    for i in range(5):
        mark = float(input(f"Enter marks for Subject {i+1}: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 5
    grade = calculate_grade(average)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)
    print("✅ Student added successfully!\n")


# ---------- Function to View All Students ----------
def view_students():
    if not students:
        print("No student records found.\n")
        return

    print("\n===== Student Records =====")
    for student in students:
        print(f"Name: {student['name']}")
        print(f"Roll No: {student['roll']}")
        print(f"Marks: {student['marks']}")
        print(f"Total: {student['total']}")
        print(f"Average: {student['average']:.2f}")
        print(f"Grade: {student['grade']}")
        print("---------------------------")


# ---------- Function to Search Student ----------
def search_student():
    roll = input("Enter Roll Number to Search: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
            print(f"Total: {student['total']}")
            print(f"Average: {student['average']:.2f}")
            print(f"Grade: {student['grade']}\n")
            return

    print("Student not found.\n")


# ---------- Function for Class Statistics ----------
def class_statistics():
    if not students:
        print("No data available.\n")
        return

    total_students = len(students)
    class_total = sum(student["average"] for student in students)
    class_average = class_total / total_students

    highest = max(students, key=lambda x: x["total"])
    lowest = min(students, key=lambda x: x["total"])

    print("\n===== Class Statistics =====")
    print(f"Total Students: {total_students}")
    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Scorer: {highest['name']} ({highest['total']})")
    print(f"Lowest Scorer: {lowest['name']} ({lowest['total']})\n")


# ---------- Main Menu ----------
while True:
    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Class Statistics")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        class_statistics()
    elif choice == "5":
        print("Exiting Program...")
        break
    else:
        print("Invalid choice! Try again.\n")