
# STUDENT GRADE MANAGER
# Week 1 - Day 2 Project

# 1. Store student records in a list
students = []


# 2. Calculate grade based on marks
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# 3. Add a new student
def add_student():

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        mark = float(input("Enter student mark: "))

        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100!")
            return

    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    student = {
        "name": name,
        "mark": mark,
        "grade": get_grade(mark)
    }

    students.append(student)

    print(f"{name} added successfully!")


# 4. Display student results
def show_results():

    if not students:
        print("\nNo student records available.")
        return

    print("\n" + "=" * 42)
    print(f"{'Name':<18}{'Mark':<12}{'Grade':<10}")
    print("=" * 42)

    for student in students:
        print(
            f"{student['name']:<18}"
            f"{student['mark']:<12.1f}"
            f"{student['grade']:<10}"
        )

    # Calculate class statistics
    marks = [student["mark"] for student in students]

    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    print("=" * 42)
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest:.1f}")
    print(f"Lowest: {lowest:.1f}")
    print("=" * 42)


# 5. Main menu
while True:

    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        add_student()

    elif choice == "2":
        show_results()

    elif choice == "3":
        print("Thank you for using Student Grade Manager!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
