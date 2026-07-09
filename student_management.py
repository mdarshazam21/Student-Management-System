class Student:
    def __init__(self, roll_no, name, age, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"

    def display(self):
        print("-" * 40)
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Age     : {self.age}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {self.grade()}")


students = []


def load_data():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                line = line.strip()
                if not line:          # skip empty lines
                    continue
                parts = line.split(",")
                if len(parts) != 4:   # skip malformed lines
                    continue
                try:
                    roll, name, age, marks = parts
                    students.append(
                        Student(
                            int(roll),
                            name,
                            int(age),
                            float(marks)
                        )
                    )
                except ValueError:
                    # skip lines with invalid numeric data
                    continue
    except FileNotFoundError:
        pass


def save_data():
    with open("students.txt", "w") as file:
        for student in students:
            # Use a real newline character, not "\\n"
            file.write(
                f"{student.roll_no},{student.name},{student.age},{student.marks}\n"
            )


def add_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student.roll_no == roll:
                print("Roll Number already exists!")
                return

        name = input("Enter Name: ")
        if not name.strip():
            print("Name cannot be empty!")
            return

        age = int(input("Enter Age: "))
        if age <= 0:
            print("Invalid age!")
            return

        marks = float(input("Enter Marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return

        students.append(Student(roll, name, age, marks))
        print("Student Added Successfully!")

    except ValueError:
        print("Invalid Input! Please enter valid numbers.")


def display_students():
    if not students:
        print("No Student Records Found.")
        return

    for student in students:
        student.display()


def search_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student.roll_no == roll:
                student.display()
                return

        print("Student Not Found.")

    except ValueError:
        print("Invalid Roll Number.")


def search_by_name():
    name = input("Enter Name: ").lower()
    found = False

    for student in students:
        if student.name.lower() == name:
            student.display()
            found = True

    if not found:
        print("Student Not Found.")


def update_marks():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student.roll_no == roll:
                new_marks = float(input("Enter New Marks (0-100): "))

                if new_marks < 0 or new_marks > 100:
                    print("Marks must be between 0 and 100.")
                    return

                student.marks = new_marks
                print("Marks Updated Successfully.")
                return

        print("Student Not Found.")

    except ValueError:
        print("Invalid Input.")


def delete_student():
    try:
        roll = int(input("Enter Roll Number: "))

        for student in students:
            if student.roll_no == roll:
                students.remove(student)
                print("Student Deleted Successfully.")
                return

        print("Student Not Found.")

    except ValueError:
        print("Invalid Roll Number.")


def average_marks():
    if not students:
        print("No Student Records.")
        return

    total = sum(student.marks for student in students)
    average = total / len(students)

    print(f"Average Marks = {average:.2f}")


def highest_marks():
    if not students:
        print("No Student Records.")
        return

    top_student = max(students, key=lambda student: student.marks)

    print("\nTop Scoring Student")
    top_student.display()


def sort_students():
    if not students:
        print("No Student Records.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student.marks,
        reverse=True
    )

    print("\nStudents Sorted by Marks")

    for student in sorted_students:
        student.display()


# Load saved data
load_data()


# Main Menu
while True:
    print(f"""
========== STUDENT MANAGEMENT SYSTEM ==========
1. Add Student
2. Display All Students
3. Search Student by Roll Number
4. Search Student by Name
5. Update Marks
6. Delete Student
7. Average Marks
8. Highest Marks
9. Sort Students by Marks
10. Save Data
11. Exit
""")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        search_by_name()
    elif choice == "5":
        update_marks()
    elif choice == "6":
        delete_student()
    elif choice == "7":
        average_marks()
    elif choice == "8":
        highest_marks()
    elif choice == "9":
        sort_students()
    elif choice == "10":
        save_data()
        print("Data Saved Successfully.")
    elif choice == "11":
        save_data()
        print("Data Saved.")
        print("Thank You!")
        break
    else:
        print("Invalid Choice. Please try again.")
