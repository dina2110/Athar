import csv

def calculate_average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


def get_letter_grade(average):
    """Convert a numeric average into a letter grade."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def process_students(csv_file):
    """Read students from a CSV file and print their averages and grades."""
    try:
        with open(csv_file, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {"Student", "Mark1", "Mark2", "Mark3"}
            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                print("Error: CSV must contain Student, Mark1, Mark2, and Mark3 columns.")
                return

            student_count = 0
            print("\nStudent Results")
            print("-" * 50)

            for row_number, row in enumerate(reader, start=2):
                name = (row.get("Student") or "").strip()
                mark_values = [row.get("Mark1"), row.get("Mark2"), row.get("Mark3")]

                if not name or any(value is None or value.strip() == "" for value in mark_values):
                    print(f"Row {row_number}: skipped because a name or mark is missing.")
                    continue

                try:
                    marks = [float(value) for value in mark_values]
                except ValueError:
                    print(f"Row {row_number}: skipped because a mark is not a number.")
                    continue

                if any(mark < 0 or mark > 100 for mark in marks):
                    print(f"Row {row_number}: skipped because marks must be from 0 to 100.")
                    continue

                average = calculate_average(marks)
                grade = get_letter_grade(average)

                print(f"{name}: Average = {average:.2f}, Grade = {grade}")
                student_count += 1

            if student_count == 0:
                print("No valid student records were found.")

    except FileNotFoundError:
        print(f"Error: File '{csv_file}' was not found.")
    except OSError as error:
        print(f"Error reading the file: {error}")


if __name__ == "__main__":
    process_students("marks.csv")
