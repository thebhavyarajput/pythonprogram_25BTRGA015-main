from datetime import date

SUBJECTS = ("Mathematics", "Python Programming", "Data Structures", "Operating Systems")
GRADE_SCALE = ("O", "A+", "A", "B+", "B", "C", "F")


def assign_grade(average_marks):
    if average_marks >= 90:
        return GRADE_SCALE[0]
    elif average_marks >= 80:
        return GRADE_SCALE[1]
    elif average_marks >= 70:
        return GRADE_SCALE[2]
    elif average_marks >= 60:
        return GRADE_SCALE[3]
    elif average_marks >= 50:
        return GRADE_SCALE[4]
    elif average_marks >= 40:
        return GRADE_SCALE[5]
    else:
        return GRADE_SCALE[6]


def add_student(records):
    roll_no = input("Enter roll number: ").strip().upper()
    name = input("Enter student name: ").strip().title()
    marks = []

    for subject in SUBJECTS:
        score = float(input(f"Enter marks for {subject} (0-100): "))
        marks.append(score)

    subject_scores = {SUBJECTS[i]: marks[i] for i in range(len(SUBJECTS))}
    total_marks = sum(marks)
    average_marks = total_marks / len(SUBJECTS)
    failed_any = any(score < 40 for score in marks)
    grade = "F" if failed_any else assign_grade(average_marks)

    records[roll_no] = {
        "name": name,
        "marks_list": marks,
        "subject_scores": subject_scores,
        "total": total_marks,
        "average": average_marks,
        "grade": grade,
        "recorded_on": date.today().isoformat(),
    }
    print(f"Student '{name}' ({roll_no}) added with Grade {grade}.")


def display_all_students(records):
    if not records:
        print("No student records available.")
        return

    print("\n--- Student Grade Report ---")
    for roll_no, info in records.items():
        subject_text = ", ".join(
            f"{sub}: {val:.1f}" for sub, val in info["subject_scores"].items()
        )
        print(
            f"Roll: {roll_no} | Name: {info['name']} | {subject_text} | "
            f"Total: {info['total']:.1f} | Avg: {info['average']:.2f}% | "
            f"Grade: {info['grade']} | Date: {info['recorded_on']}"
        )


def display_class_analytics(records):
    if not records:
        print("No student records available for analytics.")
        return

    ranked_list = sorted(
        records.items(), key=lambda item: item[1]["average"], reverse=True
    )
    top_three = ranked_list[:3]

    passed_set = {r for r, d in records.items() if d["grade"] != "F"}
    distinction_set = {r for r, d in records.items() if d["average"] >= 75 and d["grade"] != "F"}
    failed_set = set(records.keys()) - passed_set

    grade_distribution = {
        g: sum(1 for d in records.values() if d["grade"] == g)
        for g in GRADE_SCALE
        if any(d["grade"] == g for d in records.values())
    }

    print("\n--- Class Analytics ---")
    print("Top Performers:")
    for rank, (roll_no, info) in enumerate(top_three, start=1):
        print(f"  Rank {rank}: {info['name']} ({roll_no}) - {info['average']:.2f}% [{info['grade']}]")

    print(f"Passed Roll Numbers      : {sorted(passed_set)}")
    print(f"Distinction Roll Numbers : {sorted(distinction_set)}")
    print(f"Failed Roll Numbers      : {sorted(failed_set)}")
    print(f"Grade Distribution       : {grade_distribution}")


def search_student(records):
    roll_no = input("Enter roll number to search: ").strip().upper()
    student = records.get(roll_no)
    if not student:
        print("Student not found.")
        return

    print(f"\nGrade Card for {student['name']} ({roll_no}):")
    for subject, score in student["subject_scores"].items():
        print(f"  {subject}: {score:.1f}")
    print(f"  Total   : {student['total']:.1f} / {len(SUBJECTS) * 100}")
    print(f"  Average : {student['average']:.2f}%")
    print(f"  Grade   : {student['grade']}")


student_records = {}

while True:
    print("\n--- Student Grading System ---")
    print("1. Add Student Marks")
    print("2. Display All Grade Reports")
    print("3. View Class Analytics and Toppers")
    print("4. Search Student by Roll Number")
    print("5. Exit")

    option = input("Select an option (1-5): ").strip()

    if option == "1":
        add_student(student_records)
    elif option == "2":
        display_all_students(student_records)
    elif option == "3":
        display_class_analytics(student_records)
    elif option == "4":
        search_student(student_records)
    elif option == "5":
        print("Exiting Student Grading System.")
        break
    else:
        print("Invalid option. Try again.")
