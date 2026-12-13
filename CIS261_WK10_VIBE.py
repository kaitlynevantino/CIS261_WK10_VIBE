print("Hello World")
#Kaitlyne Vantino
#CIS261
#Week 10 VIBE Coding

# ==========================================
# PART 1: CALCULATE AVERAGE
# ==========================================

def calculate_average(test1, test2, test3):

    average = (test1 + test2 + test3) / 3

    return average


# ==========================================
# PART 2: CALCULATE LETTER GRADE
# ==========================================

def calculate_letter_grade(average):

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    return grade


# ==========================================
# PART 3: ADD NEW STUDENT
# ==========================================

def add_student(students):

    print("\n========== ADD NEW STUDENT ==========")

    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    student_id = input("Enter student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    # Check for duplicate student ID
    for student in students:
        if student["id"] == student_id:
            print("A student with this ID already exists.")
            return

    try:

        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))

        # Validate test scores
        if not all(0 <= score <= 100 for score in
                   [test1, test2, test3]):

            print("Test scores must be between 0 and 100.")
            return

    except ValueError:

        print("Please enter valid numeric test scores.")
        return

    # Calculate average and letter grade
    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    # Create student dictionary
    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }

    # Add student to list
    students.append(student)

    print("\nStudent added successfully!")
    print(f"Student Name: {name}")
    print(f"Student ID: {student_id}")
    print(f"Average Score: {average:.2f}")
    print(f"Letter Grade: {grade}")


# ==========================================
# PART 4: DISPLAY ALL STUDENTS
# ==========================================

def display_all_students(students):

    print("\n================ STUDENT RECORDS ================")

    if len(students) == 0:
        print("No student records available.")
        return

    print(
        f"{'Name':<20}"
        f"{'ID':<12}"
        f"{'Test 1':>9}"
        f"{'Test 2':>9}"
        f"{'Test 3':>9}"
        f"{'Average':>10}"
        f"{'Grade':>8}"
    )

    print("-" * 77)

    for student in students:

        print(
            f"{student['name']:<20}"
            f"{student['id']:<12}"
            f"{student['test1']:>9.2f}"
            f"{student['test2']:>9.2f}"
            f"{student['test3']:>9.2f}"
            f"{student['average']:>10.2f}"
            f"{student['grade']:>8}"
        )

    print("=" * 77)


# ==========================================
# PART 5: CLASS STATISTICS
# ==========================================

def calculate_class_statistics(students):

    if len(students) == 0:
        print("\nNo student records available for statistics.")
        return

    averages = [student["average"] for student in students]

    highest_average = max(averages)
    lowest_average = min(averages)
    class_average = sum(averages) / len(averages)

    print("\n========== CLASS STATISTICS ==========")
    print(f"Total Students: {len(students)}")
    print(f"Highest Average: {highest_average:.2f}")
    print(f"Lowest Average: {lowest_average:.2f}")
    print(f"Class Average: {class_average:.2f}")
    print("======================================")


# ==========================================
# PART 6: SEARCH STUDENT BY NAME
# ==========================================

def search_student(students):

    print("\n========== SEARCH STUDENT ==========")

    search_name = input("Enter student name to search: ").strip()

    found_students = [
        student for student in students
        if student["name"].lower() == search_name.lower()
    ]

    if len(found_students) == 0:

        print("No student found with that name.")

    else:

        print("\nStudent Search Results:")

        for student in found_students:

            print("----------------------------------")
            print(f"Name: {student['name']}")
            print(f"Student ID: {student['id']}")
            print(f"Test 1: {student['test1']:.2f}")
            print(f"Test 2: {student['test2']:.2f}")
            print(f"Test 3: {student['test3']:.2f}")
            print(f"Average: {student['average']:.2f}")
            print(f"Letter Grade: {student['grade']}")
            print("----------------------------------")


# ==========================================
# PART 7: SAVE STUDENT RECORDS TO FILE
# ==========================================

def save_students_to_file(students, filename):

    try:

        with open(filename, "w") as file:

            for student in students:

                line = (
                    f"{student['name']}|"
                    f"{student['id']}|"
                    f"{student['test1']}|"
                    f"{student['test2']}|"
                    f"{student['test3']}|"
                    f"{student['average']}|"
                    f"{student['grade']}\n"
                )

                file.write(line)

        print(f"\nSuccessfully saved {len(students)} student records.")

    except OSError as error:

        print(f"Error saving student records: {error}")


# ==========================================
# PART 8: LOAD STUDENT RECORDS FROM FILE
# ==========================================

def load_students_from_file(filename):

    students = []

    try:

        with open(filename, "r") as file:

            for line in file:

                parts = line.strip().split("|")

                if len(parts) == 7:

                    try:

                        student = {
                            "name": parts[0],
                            "id": parts[1],
                            "test1": float(parts[2]),
                            "test2": float(parts[3]),
                            "test3": float(parts[4]),
                            "average": float(parts[5]),
                            "grade": parts[6]
                        }

                        # Validate loaded data
                        if not all(
                            0 <= student[key] <= 100
                            for key in ["test1", "test2", "test3"]
                        ):
                            continue

                        # Recalculate average and grade
                        student["average"] = calculate_average(
                            student["test1"],
                            student["test2"],
                            student["test3"]
                        )

                        student["grade"] = calculate_letter_grade(
                            student["average"]
                        )

                        students.append(student)

                    except ValueError:

                        print("Skipping an invalid student record.")

        print(f"Successfully loaded {len(students)} student records.")

    except FileNotFoundError:

        print("No existing student file found. Starting a new file.")

    except OSError as error:

        print(f"Error loading student records: {error}")

    return students


# ==========================================
# PART 9: MAIN FUNCTION
# ==========================================

def main():

    filename = "student_grades.txt"

    print("\n======================================")
    print("       STUDENT GRADE CALCULATOR")
    print("======================================")

    # Load previously saved student records
    students = load_students_from_file(filename)

    # Main program loop
    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Calculate Class Statistics")
        print("4. Search Student by Name")
        print("5. Save Student Records")
        print("6. Exit")
        print("===============================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_student(students)
            save_students_to_file(students, filename)

        elif choice == "2":

            display_all_students(students)

        elif choice == "3":

            calculate_class_statistics(students)

        elif choice == "4":

            search_student(students)

        elif choice == "5":

            save_students_to_file(students, filename)

        elif choice == "6":

            save_students_to_file(students, filename)

            print("\nExiting Student Grade Calculator.")
            print("Thank you for using the program!")
            break

        elif choice.upper() == "ESC":

            save_students_to_file(students, filename)

            print("\nExiting Student Grade Calculator.")
            print("Thank you for using the program!")
            break

        else:

            print("Invalid choice. Please select 1-6 or ESC.")


# ==========================================
# RUN PROGRAM
# ==========================================

main()