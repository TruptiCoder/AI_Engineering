import csv
from pathlib import Path
from student_manager.storage import load_students
from student_manager.manager import add_student

BASE_DIR = Path(__file__).resolve().parents[2]
EXPORT_DIR = BASE_DIR / "exports"

def export_students():
    students = load_students()
    
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    csv_file = EXPORT_DIR / "students.csv"
    
    field_names = ["id", "name", "age", "marks"]
    
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=field_names)
        writer.writeheader()
        writer.writerows(students)
        
    return csv_file

def import_students(csv_file: Path):
    imported_count = 0
    
    with open(csv_file, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required_fields = {"name", "age", "marks"}
        
        if not reader.fieldnames or not required_fields.issubset(reader.fieldnames):
            raise ValueError("CSV must contain name, age and marks columns.")
        
        for row in reader:
            add_student(
                name=row["name"],
                age=int(row["age"]),
                marks=float(row["marks"])
            )
            imported_count += 1
            
    return imported_count