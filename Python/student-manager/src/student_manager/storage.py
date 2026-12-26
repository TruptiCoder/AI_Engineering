from pathlib import Path
import json
from student_manager.exceptions import DataCorruptionError

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# JSON storage location
DATA_FILE = BASE_DIR / "data" / "students.json"

def load_students():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            students = json.load(f)

    except json.JSONDecodeError as e:
        raise DataCorruptionError(
            f"Student data file contains invalid JSON: {e}"
        ) from e

    if not isinstance(students, list):
        raise DataCorruptionError(
            "Student data must contain a JSON list."
        )

    return students
    
def save_students(students):
    """Save Student records to JSON."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(students, f, indent=4)
