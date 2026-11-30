"""
Student Record and Academic Management System
Unit 2: Data Organization using Python Collections

Demonstrates strings, lists, tuples, sets, and dictionaries.
Note: Records are stored in memory and will reset when the program closes.
"""

students = []  # List of dictionaries: the complete student collection


def get_non_empty(prompt):
    """Read text and reject blank input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_number(prompt, minimum=None, maximum=None):
    """Read a valid number, optionally checking its range."""
    while True:
        try:
            value = float(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Enter a value of at least {minimum}.")
            elif maximum is not None and value > maximum:
                print(f"Enter a value of at most {maximum}.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number.")


def find_student_index(roll_number):
    """Return the index of a student, or -1 if not found."""
    for index, student in enumerate(students):
        if student["roll_number"][0].lower() == roll_number.lower():
            return index
    return -1


def calculate_average(marks):
    """Calculate average marks from a list of subject marks."""
    if not marks:
        return 0
    return sum(marks) / len(marks)


def calculate_grade(average):
    """Return a grade using the sample grading scale for this project."""
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def display_one_student(student):
    """Display one complete student dictionary in a readable format."""
    average = calculate_average(student["marks"])
    print("-" * 45)
    print("Roll Number       :", student["roll_number"][0])
    print("Registration No.  :", student["registration_number"][0])
    print("Name              :", student["name"])
    print("Department        :", student["department"])
    print("Date of Birth     :", "-".join(student["date_of_birth"]))
    print("Subjects          :", ", ".join(student["subjects"]))
    print("Marks             :", student["marks"])
    print("Attendance (%)    :", student["attendance"])
    print("Average           :", f"{average:.2f}")
    print("Grade             :", calculate_grade(average))
    print("Email             :", student["contact"]["email"])
    print("Phone             :", student["contact"]["phone"])
    print("Clubs             :", ", ".join(sorted(student["clubs"])) or "None")
    print("-" * 45)


def add_student():
    """Create a student dictionary and append it to the student list."""
    print("\n--- Add Student ---")
    roll = get_non_empty("Enter roll number: ")
    if find_student_index(roll) != -1:
        print("A student with this roll number already exists.")
        return

    registration = get_non_empty("Enter registration number: ")
    name = get_non_empty("Enter student name: ").title()
    department = get_non_empty("Enter department: ").upper()
    dob_text = get_non_empty("Enter date of birth (DD-MM-YYYY): ")
    dob_parts = dob_text.split("-")
    if len(dob_parts) != 3 or not all(part.isdigit() for part in dob_parts):
        print("Date must use DD-MM-YYYY format.")
        return

    subjects = []
    marks = []
    subject_count = int(get_number("How many subjects? ", 1, 10))
    for number in range(subject_count):
        subject = get_non_empty(f"Enter subject {number + 1}: ").title()
        mark = get_number(f"Enter marks for {subject} (0-100): ", 0, 100)
        subjects.append(subject)
        marks.append(mark)

    attendance = get_number("Enter attendance percentage (0-100): ", 0, 100)
    email = get_non_empty("Enter email ID: ")
    phone = get_non_empty("Enter phone number: ")
    club_text = input("Enter clubs separated by commas (or press Enter for none): ")
    clubs = {club.strip().title() for club in club_text.split(",") if club.strip()}

    # Tuples hold fixed identity/date values; lists hold changeable subject data.
    student = {
        "roll_number": (roll,),
        "registration_number": (registration,),
        "name": name,
        "department": department,
        "date_of_birth": tuple(dob_parts),
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance,
        "contact": {"email": email, "phone": phone},
        "clubs": clubs
    }
    students.append(student)
    print("Student record added successfully.")


def display_students():
    """Display all student records."""
    print("\n--- All Student Records ---")
    if not students:
        print("No student records available.")
        return
    for student in students:
        display_one_student(student)


def search_student():
    """Search for a student using the roll number."""
    print("\n--- Search Student ---")
    roll = get_non_empty("Enter roll number to search: ")
    index = find_student_index(roll)
    if index == -1:
        print("Student record not found.")
    else:
        display_one_student(students[index])


def update_student():
    """Update selected changeable fields in a student record."""
    print("\n--- Update Student ---")
    roll = get_non_empty("Enter roll number to update: ")
    index = find_student_index(roll)
    if index == -1:
        print("Student record not found.")
        return

    student = students[index]
    print("1. Name  2. Department  3. Email  4. Phone  5. Attendance")
    print("6. Update marks for an existing subject")
    choice = input("Choose field to update: ").strip()

    if choice == "1":
        student["name"] = get_non_empty("Enter new name: ").title()
    elif choice == "2":
        student["department"] = get_non_empty("Enter new department: ").upper()
    elif choice == "3":
        student["contact"]["email"] = get_non_empty("Enter new email: ")
    elif choice == "4":
        student["contact"]["phone"] = get_non_empty("Enter new phone: ")
    elif choice == "5":
        student["attendance"] = get_number("Enter new attendance (0-100): ", 0, 100)
    elif choice == "6":
        if not student["subjects"]:
            print("No subjects are available.")
            return
        for i, subject in enumerate(student["subjects"], start=1):
            print(f"{i}. {subject} (current marks: {student['marks'][i-1]})")
        subject_index = int(get_number("Select subject number: ", 1, len(student["subjects"]))) - 1
        student["marks"][subject_index] = get_number("Enter new marks (0-100): ", 0, 100)
    else:
        print("Invalid update option.")
        return
    print("Student record updated successfully.")


def delete_student():
    """Delete a student record using the roll number."""
    print("\n--- Delete Student ---")
    roll = get_non_empty("Enter roll number to delete: ")
    index = find_student_index(roll)
    if index == -1:
        print("Student record not found.")
        return
    removed = students.pop(index)
    print(f"Record for {removed['name']} deleted successfully.")


def show_highest_scorer():
    """Find and display the student with the highest average."""
    print("\n--- Highest Scorer ---")
    if not students:
        print("No student records available.")
        return
    highest = max(students, key=lambda student: calculate_average(student["marks"]))
    display_one_student(highest)


def list_by_department():
    """Display students belonging to a selected department."""
    print("\n--- Students by Department ---")
    if not students:
        print("No student records available.")
        return
    department = get_non_empty("Enter department: ").upper()
    matches = [student for student in students if student["department"] == department]
    if not matches:
        print("No students found in this department.")
    else:
        for student in matches:
            display_one_student(student)


def count_students():
    """Display the number of student records."""
    print("\nTotal number of students:", len(students))


def generate_reports():
    """Use sets to report unique departments, subjects, and clubs."""
    print("\n--- Collection Reports ---")
    if not students:
        print("No student records available.")
        return
    departments = {student["department"] for student in students}
    subjects = {subject for student in students for subject in student["subjects"]}
    clubs = {club for student in students for club in student["clubs"]}
    print("Unique departments:", sorted(departments))
    print("Unique subjects:", sorted(subjects))
    print("Unique clubs:", sorted(clubs) if clubs else "None")


def main():
    """Display the menu and call the selected operation."""
    while True:
        print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average and Grade (search by roll number)")
        print("7. Find Highest Scorer")
        print("8. List Students by Department")
        print("9. Count Students")
        print("10. Generate Collection Reports")
        print("11. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            roll = get_non_empty("Enter roll number: ")
            index = find_student_index(roll)
            if index == -1:
                print("Student record not found.")
            else:
                student = students[index]
                average = calculate_average(student["marks"])
                print(f"Average: {average:.2f}")
                print("Grade:", calculate_grade(average))
        elif choice == "7":
            show_highest_scorer()
        elif choice == "8":
            list_by_department()
        elif choice == "9":
            count_students()
        elif choice == "10":
            generate_reports()
        elif choice == "11":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 11.")


if __name__ == "__main__":
    main()
