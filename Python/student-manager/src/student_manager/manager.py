from student_manager.storage import load_students, save_students
from student_manager.exceptions import ValidationError

def validate_student(name: str, age: int, marks: float):
    """Validate student information"""

    # strip() removes leading and traling whitespaces
    if not isinstance(name, str) or not name.strip():
        raise ValidationError("Student name cannot be empty.")
    
    # bool is a subclass of int in python
    if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
        raise ValidationError("Age must be a positive integer.")
    
    if isinstance(marks, bool) or not isinstance(marks, (int, float)):
        raise ValidationError("Marks must be numeric.")
    
    if not 0 <= marks <= 100:
        raise ValidationError("Marks must be between 0 and 100.")

def add_student(name: str, age: int, marks: float):
    validate_student(name, age, marks)
    students = load_students()
    
    # Generate a uniqe ID
    new_id = max(
        (student["id"] for student in students),
        default=0
    ) + 1
    
    student = {
        "id": new_id,
        "name": name,
        "age": age,
        "marks": marks
    }
    
    students.append(student)
    save_students(students)
    return student

def get_all_students():
    return load_students()

def get_student_by_id(student_id: int):
    students = load_students()
    
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def search_student_by_name(student_name: str):
    if not student_name.strip():
        raise ValidationError("Search name cannot be empty.")
    
    students = load_students()
    
    return [
        student for student in students
        if student_name.lower() in student["name"].lower()
    ]

def update_student(student_id: int, **updates):
    students = load_students()

    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return None

    allowed_fields = {"name", "age", "marks"}
    invalid_fields = set(updates) - allowed_fields

    if invalid_fields:
        raise ValidationError(
            f"Invalid fields: {', '.join(invalid_fields)}"
        )

    updated_student = {**student, **updates}

    validate_student(
        updated_student["name"],
        updated_student["age"],
        updated_student["marks"]
    )

    updated_student["name"] = updated_student["name"].strip()

    students[students.index(student)] = updated_student
    save_students(students)

    return updated_student


def delete_student(student_id: int):
    students = load_students()
    
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            return True
    return False
