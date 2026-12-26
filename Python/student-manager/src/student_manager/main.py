from pathlib import Path
from student_manager.manager import (
    add_student,
    get_all_students,
    get_student_by_id,
    search_student_by_name,
    update_student,
    delete_student,
)
from student_manager.exceptions import ValidationError
from student_manager.csv_handler import (
    export_students,
    import_students
)

def get_integer(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")


def get_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def display_menu():
    print("\n" + "=" * 40)
    print("       STUDENT RECORD MANAGER")
    print("=" * 40)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Export Students to CSV")
    print("7. Import Students from CSV")
    print("0. Exit")
    print("=" * 40)


def add_student_cli():
    name = input("Enter student name: ")
    age = get_integer("Enter student age: ")
    marks = get_float("Enter student marks: ")

    student = add_student(name, age, marks)

    print(f"\nStudent added successfully! ID: {student['id']}")


def view_students_cli():
    students = get_all_students()

    if not students:
        print("\nNo student records found.")
        return

    print("\nID\tName\tAge\tMarks")
    print("-" * 40)

    for student in students:
        print(
            f"{student['id']}\t"
            f"{student['name']}\t"
            f"{student['age']}\t"
            f"{student['marks']}"
        )


def search_student_cli():
    print("\n1. Search by ID")
    print("2. Search by Name")

    choice = input("Choose search method: ")

    if choice == "1":
        student_id = get_integer("Enter student ID: ")
        student = get_student_by_id(student_id)

        if student:
            print(student)
        else:
            print("Student not found.")

    elif choice == "2":
        name = input("Enter student name: ")
        students = search_student_by_name(name)

        if students:
            for student in students:
                print(student)
        else:
            print("No matching students found.")

    else:
        print("Invalid search option.")


def update_student_cli():
    student_id = get_integer("Enter student ID to update: ")

    student = get_student_by_id(student_id)

    if not student:
        print("Student not found.")
        return

    print("\nLeave a field empty to keep its current value.")

    name = input(f"Name [{student['name']}]: ")
    age = input(f"Age [{student['age']}]: ")
    marks = input(f"Marks [{student['marks']}]: ")

    updates = {}

    if name:
        updates["name"] = name

    if age:
        updates["age"] = int(age)

    if marks:
        updates["marks"] = float(marks)

    if not updates:
        print("No changes provided.")
        return

    updated = update_student(student_id, **updates)

    print("Student updated successfully!")
    print(updated)


def delete_student_cli():
    student_id = get_integer("Enter student ID to delete: ")

    deleted = delete_student(student_id)

    if deleted:
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def export_students_cli():
    csv_file = export_students()
    print(f"Students exported successfully: {csv_file}")


def import_students_cli():
    csv_path = input("Enter CSV file path: ").strip()

    try:
        count = import_students(Path(csv_path))
        print(f"Successfully imported {count} students.")

    except FileNotFoundError:
        print("CSV file not found.")

    except (ValueError, TypeError) as e:
        print(f"Import failed: {e}")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                add_student_cli()

            elif choice == "2":
                view_students_cli()

            elif choice == "3":
                search_student_cli()

            elif choice == "4":
                update_student_cli()

            elif choice == "5":
                delete_student_cli()
            
            elif choice == "6":
                export_students_cli()

            elif choice == "7":
                import_students_cli()

            elif choice == "0":
                print("Thank you for using Student Record Manager!")
                break

            else:
                print("Invalid choice. Please try again.")
        except ValidationError as e:
            print(f"Validation Error: {e}")


if __name__ == "__main__":
    main()
