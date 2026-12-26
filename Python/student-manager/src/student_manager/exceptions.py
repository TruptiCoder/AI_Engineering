class StudentNotFoundError(Exception):
    """Raised when a student does not exists"""

class DuplicateStudentError(Exception):
    """Raised when a student ID already exists."""

class ValidationError(Exception):
    """Raised when student data is invalid"""

class DataCorruptionError(Exception):
    """Raised when stored student data is corrupted."""