
import numpy as np
import csv
from pathlib import Path

# ==========================================
# 1. DISPLAY FUNCTIONS
# ==========================================

def display_title(title):
    print("\n" + "=" * len(title))
    print(title.upper())
    print("=" * len(title))


def display_scores(scores, students, subjects):
    print("\nStudent Scores:")

    print(f"{'Student':<15}", end="")

    for subject in subjects:
        print(f"{subject:<12}", end="")

    print()

    for i, student in enumerate(students):
        print(f"{student:<15}", end="")

        for score in scores[i]:
            print(f"{score:<12.2f}", end="")

        print()


# ==========================================
# 2. SAMPLE DATASET
# ==========================================

def get_sample_data():

    students = ["Student 1", "Student 2", "Student 3",
                "Student 4", "Student 5"]

    subjects = ["Math", "Science", "English"]

    scores = np.array([
        [80, 90, 85],
        [70, 75, 80],
        [95, 85, 90],
        [60, 70, 75],
        [85, 95, 90]
    ])

    return scores, students, subjects


# ==========================================
# 3. MANUAL DATA INPUT
# ==========================================

def get_manual_data():

    students = []
    subjects = []

    num_students = int(input("Number of students: "))
    num_subjects = int(input("Number of subjects: "))

    for i in range(num_subjects):
        subject = input(f"Enter subject {i + 1}: ")
        subjects.append(subject)

    scores = []

    for i in range(num_students):

        student = input(f"\nEnter student {i + 1} name: ")
        students.append(student)

        student_scores = []

        for subject in subjects:
            score = float(input(f"Enter {subject} score: "))
            student_scores.append(score)

        scores.append(student_scores)

    return np.array(scores), students, subjects


# ==========================================
# 4. CSV FILE INPUT
# ==========================================


from pathlib import Path
import csv

def load_csv_data():

    raw_path = input("Enter CSV file path: ").strip().strip('"')

    file_name = Path(raw_path).expanduser()

    # If the user enters a relative path,
    # check the current directory first.
    if not file_name.is_absolute():
        current_path = Path.cwd() / file_name
        script_path = Path(__file__).parent / file_name

        if current_path.exists():
            file_name = current_path
        else:
            file_name = script_path

    try:
        with open(file_name, "r", newline="") as file:

            reader = csv.reader(file)
            rows = list(reader)

            if len(rows) < 2:
                raise ValueError("CSV must contain a header and data.")

            subjects = rows[0][1:]
            students = []
            scores = []

            for row in rows[1:]:

                if len(row) != len(subjects) + 1:
                    raise ValueError("Inconsistent number of columns.")

                students.append(row[0])
                scores.append([float(value) for value in row[1:]])

            if not subjects or not students:
                raise ValueError("No student or subject data found.")

            print(f"\nSuccessfully loaded: {file_name.name}")

            return np.array(scores), students, subjects

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except (ValueError, IndexError):
        print("Error: Invalid CSV data.")

    return None, None, None

# ==========================================
# 5. CHOOSE DATA SOURCE
# ==========================================

def choose_data_source():

    display_title("Choose Data Source")

    print("1. Enter data manually")
    print("2. Load CSV file")
    print("3. Use sample dataset")

    choice = input("\nChoose an option: ")

    if choice == "1":
        return get_manual_data()

    elif choice == "2":
        return load_csv_data()

    elif choice == "3":
        return get_sample_data()

    else:
        print("Invalid choice.")
        return None, None, None


# ==========================================
# 6. AVERAGE CALCULATIONS
# ==========================================

def calculate_student_average(scores):
    return np.mean(scores, axis=1)


def calculate_subject_average(scores):
    return np.mean(scores, axis=0)


def calculate_overall_average(scores):
    return np.mean(scores)


# ==========================================
# 7. STANDARD DEVIATION
# ==========================================

def calculate_std(scores, axis=None):
    return np.std(scores, axis=axis)


# ==========================================
# 8. VARIANCE
# ==========================================

def calculate_variance(scores, axis=None):
    return np.var(scores, axis=axis)


# ==========================================
# 9. CHOOSE AVERAGE TYPE
# ==========================================

def choose_average(scores, students, subjects):

    display_title("Choose Average Type")

    print("1. Average for each student")
    print("2. Average for each subject")
    print("3. Overall average")

    choice = input("\nChoose an option: ")

    if choice == "1":

        results = calculate_student_average(scores)

        for student, average in zip(students, results):
            print(f"{student}: {average:.2f}")

    elif choice == "2":

        results = calculate_subject_average(scores)

        for subject, average in zip(subjects, results):
            print(f"{subject}: {average:.2f}")

    elif choice == "3":

        result = calculate_overall_average(scores)
        print(f"Overall Average: {result:.2f}")

    else:
        print("Invalid choice.")


# ==========================================
# 10. CHOOSE STANDARD DEVIATION OR VARIANCE
# ==========================================

def choose_statistic(scores, students, subjects, statistic):

    display_title(f"Choose {statistic}")

    print("1. For each student")
    print("2. For each subject")
    print("3. Overall")

    choice = input("\nChoose an option: ")

    if statistic == "Standard Deviation":
        calculate = calculate_std
    else:
        calculate = calculate_variance

    if choice == "1":

        results = calculate(scores, axis=1)

        for student, result in zip(students, results):
            print(f"{student}: {result:.2f}")

    elif choice == "2":

        results = calculate(scores, axis=0)

        for subject, result in zip(subjects, results):
            print(f"{subject}: {result:.2f}")

    elif choice == "3":

        result = calculate(scores)
        print(f"Overall {statistic}: {result:.2f}")

    else:
        print("Invalid choice.")


# ==========================================
# 11. MAIN ANALYSIS MENU
# ==========================================

def analyze_scores(scores, students, subjects):

    while True:

        display_title("Student Performance Analyzer")

        print("1. Display student scores")
        print("2. Calculate average")
        print("3. Calculate standard deviation")
        print("4. Calculate variance")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            display_scores(scores, students, subjects)

        elif choice == "2":

            choose_average(scores, students, subjects)

        elif choice == "3":

            choose_statistic(
                scores, students, subjects,
                "Standard Deviation"
            )

        elif choice == "4":

            choose_statistic(
                scores, students, subjects,
                "Variance"
            )

        elif choice == "5":

            print("Thank you for using the analyzer!")
            break

        else:
            print("Invalid choice. Try again.")


# ==========================================
# 12. MAIN FUNCTION
# ==========================================

def main():

    scores, students, subjects = choose_data_source()

    if scores is None:
        return

    if scores.ndim != 2 or scores.size == 0:
        print("Invalid dataset.")
        return

    if not np.all(np.isfinite(scores)):
        print("Dataset contains invalid numbers.")
        return

    analyze_scores(scores, students, subjects)


if __name__ == "__main__":
    main()
