import json

DATA_FILE = "students_data.json"
REPORT_FILE = "students_report.txt"


def load_students(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file_obj:
            data = json.load(file_obj)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Warning: Corrupted JSON detected. Starting with an empty dataset.")
        return {}
    else:
        return data


def save_students(filename, students):
    with open(filename, "w", encoding="utf-8") as file_obj:
        json.dump(students, file_obj, indent=4)


def add_student_record(filename):
    students = load_students(filename)
    try:
        roll_no = input("Enter roll number: ").strip().upper()
        if not roll_no:
            raise ValueError("Roll number cannot be empty.")
        if roll_no in students:
            raise ValueError(f"Roll number '{roll_no}' already exists.")

        name = input("Enter student name: ").strip().title()
        department = input("Enter department: ").strip().upper()
        marks = float(input("Enter aggregate percentage (0-100): "))
        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")
    except ValueError as err:
        print(f"Input Error: {err}")
    else:
        students[roll_no] = {
            "name": name,
            "department": department,
            "percentage": round(marks, 2),
        }
        save_students(filename, students)
        print(f"Record saved for {name} ({roll_no}).")
    finally:
        print("Add student transaction ended.")


def view_all_students(filename):
    students = load_students(filename)
    if not students:
        print("No student records found in file.")
        return

    print("\n--- Stored Student Records ---")
    for roll_no, info in students.items():
        print(
            f"Roll: {roll_no} | Name: {info['name']} | "
            f"Dept: {info['department']} | Percentage: {info['percentage']:.2f}%"
        )


def search_student_record(filename):
    students = load_students(filename)
    roll_no = input("Enter roll number to search: ").strip().upper()
    try:
        if roll_no not in students:
            raise KeyError(f"No student found with roll number '{roll_no}'.")
        record = students[roll_no]
    except KeyError as err:
        print(f"Lookup Error: {err}")
    else:
        print(
            f"Found -> Roll: {roll_no}, Name: {record['name']}, "
            f"Department: {record['department']}, Percentage: {record['percentage']:.2f}%"
        )


def update_student_marks(filename):
    students = load_students(filename)
    try:
        roll_no = input("Enter roll number to update: ").strip().upper()
        if roll_no not in students:
            raise KeyError(f"Student '{roll_no}' does not exist.")
        new_marks = float(input("Enter updated percentage (0-100): "))
        if new_marks < 0 or new_marks > 100:
            raise ValueError("Percentage must be within 0 to 100.")
    except (KeyError, ValueError) as err:
        print(f"Update Error: {err}")
    else:
        students[roll_no]["percentage"] = round(new_marks, 2)
        save_students(filename, students)
        print(f"Updated percentage for {roll_no} to {new_marks:.2f}%.")


def delete_student_record(filename):
    students = load_students(filename)
    roll_no = input("Enter roll number to delete: ").strip().upper()
    try:
        if roll_no not in students:
            raise KeyError(f"Student '{roll_no}' not found.")
        removed = students.pop(roll_no)
    except KeyError as err:
        print(f"Delete Error: {err}")
    else:
        save_students(filename, students)
        print(f"Removed student '{removed['name']}' ({roll_no}).")


def export_text_report(json_file, text_file):
    students = load_students(json_file)
    if not students:
        print("No records available to export.")
        return

    report_lines = ["STUDENT DATA REPORT\n", "=" * 55 + "\n"]
    for roll_no, info in sorted(students.items()):
        line = (
            f"{roll_no:<12} | {info['name']:<20} | "
            f"{info['department']:<6} | {info['percentage']:>6.2f}%\n"
        )
        report_lines.append(line)

    with open(text_file, "w", encoding="utf-8") as report_out:
        report_out.writelines(report_lines)

    with open(text_file, "r", encoding="utf-8") as report_in:
        print("\n" + report_in.read().rstrip())
    print(f"Text report saved to '{text_file}'.")


while True:
    print("\n--- Student Data Manager (File Based) ---")
    print("1. Add Student Record")
    print("2. View All Student Records")
    print("3. Search Student Record")
    print("4. Update Student Percentage")
    print("5. Delete Student Record")
    print("6. Export Text Report")
    print("7. Exit")

    choice = input("Select an option (1-7): ").strip()

    if choice == "1":
        add_student_record(DATA_FILE)
    elif choice == "2":
        view_all_students(DATA_FILE)
    elif choice == "3":
        search_student_record(DATA_FILE)
    elif choice == "4":
        update_student_marks(DATA_FILE)
    elif choice == "5":
        delete_student_record(DATA_FILE)
    elif choice == "6":
        export_text_report(DATA_FILE, REPORT_FILE)
    elif choice == "7":
        print("Exiting Student Data Manager.")
        break
    else:
        print("Invalid choice. Select 1 to 7.")
