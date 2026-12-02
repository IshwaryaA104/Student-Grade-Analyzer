"""
Student Grade Analyzer
A beginner-friendly Python application to calculate student performance.
"""

def get_valid_mark(subject):
    """Read a mark between 0 and 100."""
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_grade(average):
    """Return a letter grade based on the average mark."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def analyze_student(name, marks):
    """Calculate total, average, grade, and pass/fail status."""
    total = sum(marks.values())
    average = total / len(marks)
    # A student passes only if every subject mark is at least 35.
    status = "PASS" if all(mark >= 35 for mark in marks.values()) else "FAIL"

    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": calculate_grade(average),
        "status": status,
    }


def display_report(report):
    """Print a formatted student performance report."""
    print("\n" + "=" * 46)
    print("             STUDENT PERFORMANCE REPORT")
    print("=" * 46)
    print(f"Student Name : {report['name']}")
    print("-" * 46)
    print(f"{'Subject':<25}{'Marks':>10}")
    print("-" * 46)

    for subject, mark in report["marks"].items():
        print(f"{subject:<25}{mark:>10.2f}")

    print("-" * 46)
    print(f"{'Total Marks':<25}{report['total']:>10.2f}")
    print(f"{'Average':<25}{report['average']:>10.2f}")
    print(f"{'Grade':<25}{report['grade']:>10}")
    print(f"{'Result':<25}{report['status']:>10}")
    print("=" * 46)

    if report["status"] == "PASS":
        print("Congratulations! Keep up the good work.")
    else:
        print("Some subjects are below 35. Keep practising!")
    print("=" * 46)


def main():
    print("=" * 46)
    print("             STUDENT GRADE ANALYZER")
    print("=" * 46)

    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Student name cannot be empty.")

    while True:
        try:
            subject_count = int(input("Enter number of subjects (1-10): "))
            if 1 <= subject_count <= 10:
                break
            print("Please enter a number from 1 to 10.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    marks = {}
    for number in range(1, subject_count + 1):
        while True:
            subject = input(f"Enter name of subject {number}: ").strip()
            if subject and subject not in marks:
                break
            if not subject:
                print("Subject name cannot be empty.")
            else:
                print("This subject is already entered. Use a different name.")
        marks[subject] = get_valid_mark(subject)

    report = analyze_student(name, marks)
    display_report(report)


if __name__ == "__main__":
    main()
