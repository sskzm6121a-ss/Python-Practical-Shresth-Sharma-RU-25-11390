# Unit: 1
# Question Number: 1.3

SUBJECTS = ("Maths", "Physics", "Chemistry", "English")
PASS_MARK = 40
MAX_MARK = 100

SAMPLE_STUDENTS = (
    (101, "Aarav Mehta", (88, 92, 79, 85)),
    (102, "Diya Sharma", (67, 72, 58, 74)),
    (103, "Kabir Singh", (45, 38, 52, 49)),
    (104, "Meera Nair", (95, 98, 91, 96)),
    (105, "Rohan Das", (34, 41, 29, 47)),
    (106, "Sana Khan", (72, 65, 80, 70)),
    (107, "Vikram Rao", (55, 60, 48, 62)),
    (108, "Isha Patel", (81, 77, 84, 79)),
)


def read_int(prompt, low, high):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print(f"  '{raw}' is not a whole number.")
            continue
        if value < low or value > high:
            print(f"  Value must be between {low} and {high}.")
            continue
        return value


def read_name(prompt):
    while True:
        name = input(prompt).strip()
        if name and all(part.isalpha() for part in name.split()):
            return name.title()
        print("  Name must contain only letters and spaces.")


def collect_students(count):
    students = ()
    used_rolls = set()
    for index in range(1, count + 1):
        print(f"\n--- Student {index} of {count} ---")
        while True:
            roll_no = read_int("Roll number: ", 1, 99999)
            if roll_no in used_rolls:
                print("  That roll number is already used.")
                continue
            used_rolls.add(roll_no)
            break
        name = read_name("Name: ")
        marks = tuple(read_int(f"Marks in {subject} (0-{MAX_MARK}): ", 0, MAX_MARK) for subject in SUBJECTS)
        students += ((roll_no, name, marks),)
    return students


def letter_grade(percentage, passed_all):
    if not passed_all:
        return "F"
    if percentage >= 75:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def analyse(students):
    results = []
    for roll_no, name, (m1, m2, m3, m4) in students:
        marks = (m1, m2, m3, m4)
        total = m1 + m2 + m3 + m4
        percentage = total / (len(SUBJECTS) * MAX_MARK) * 100
        passed_all = all(mark >= PASS_MARK for mark in marks)
        grade = letter_grade(percentage, passed_all)
        results.append((roll_no, name, marks, total, round(percentage, 2), grade, passed_all))
    return tuple(results)


def print_table(results):
    header = f"{'Roll':<6}{'Name':<16}" + "".join(f"{s[:5]:>7}" for s in SUBJECTS) + f"{'Total':>8}{'Pct':>9}{'Grade':>7}"
    line = "-" * len(header)
    print(line)
    print(header)
    print(line)
    for roll_no, name, marks, total, pct, grade, _ in results:
        row = f"{roll_no:<6}{name:<16}" + "".join(f"{m:>7}" for m in marks) + f"{total:>8}{pct:>8.2f}%{grade:>7}"
        print(row)
    print(line)


def subject_averages(results):
    columns = tuple(zip(*(r[2] for r in results)))
    return tuple(sum(column) / len(column) for column in columns)


def subject_toppers(results):
    toppers = []
    for position, subject in enumerate(SUBJECTS):
        best = max(results, key=lambda r: r[2][position])
        toppers.append((subject, best[1], best[2][position]))
    return tuple(toppers)


def grade_distribution(results):
    distribution = {}
    for grade in ("A", "B", "C", "D", "F"):
        distribution[grade] = sum(1 for r in results if r[5] == grade)
    return distribution


def full_report(students):
    if not students:
        print("  No student data yet. Enter students or load sample data first.")
        return
    results = analyse(students)
    print("\n=========== CLASS GRADEBOOK ===========")
    print_table(results)

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper     : {topper[1]} (Roll {topper[0]}) with {topper[4]:.2f}%")
    print(f"Lowest scorer    : {lowest[1]} (Roll {lowest[0]}) with {lowest[4]:.2f}%")

    print("\nSubject-wise averages:")
    for subject, average in zip(SUBJECTS, subject_averages(results)):
        print(f"  {subject:<12}{average:>8.2f}")

    print("\nSubject-wise toppers:")
    for subject, name, mark in subject_toppers(results):
        print(f"  {subject:<12}{name:<16}{mark:>4}")

    passing_all = sum(1 for r in results if r[6])
    print(f"\nStudents passing all subjects: {passing_all} of {len(results)}")

    print("\nGrade distribution:")
    for grade, count in grade_distribution(results).items():
        print(f"  Grade {grade}: {'#' * count} ({count})")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: (-r[4], r[1])))
    print("\nRanked student names (by percentage):")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank:>2}. {name}")
    print(f"\nRanked tuple: {ranked}")


def search_student(students):
    if not students:
        print("  No student data yet.")
        return
    roll_no = read_int("Enter roll number to search: ", 1, 99999)
    for result in analyse(students):
        if result[0] == roll_no:
            print_table((result,))
            return
    print("  No student with that roll number.")


def main():
    students = ()
    while True:
        print("\n===== IMMUTABLE GRADEBOOK =====")
        print("1. Enter students manually")
        print("2. Load sample class data")
        print("3. Show full report")
        print("4. Search by roll number")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            count = read_int("How many students? (1-30): ", 1, 30)
            students = collect_students(count)
            print(f"\n  Stored {len(students)} students as a nested tuple.")
        elif choice == "2":
            students = SAMPLE_STUDENTS
            print(f"  Loaded {len(students)} sample students.")
        elif choice == "3":
            full_report(students)
        elif choice == "4":
            search_student(students)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice, please try again.")


if __name__ == "__main__":
    main()
