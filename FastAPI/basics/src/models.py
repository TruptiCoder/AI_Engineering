from pydantic import BaseModel, EmailStr, Field, field_validator, computed_field

class Student(BaseModel):
    id: str = Field(...)
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., le=100, ge=0)
    email: EmailStr
    course: str = Field(..., max_length=50)
    marks: int = Field(..., ge=0, le=100)
    
    # Custome Rule: name must contain only letters and spaces
    @field_validator('name')
    @classmethod
    def check_name(cls, value: str):
        if not value.replace(' ', "").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        return value.title()
    
    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return 'A+'
        elif self.marks >= 80:
            return 'A'
        elif self.marks >= 70:
            return 'B'
        elif self.marks >= 60:
            return 'C'
        else:
            return "F"

class StudentUpdate(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=50)
    age: int | None = Field(None, le=100, ge=0)
    email: EmailStr | None = None
    course: str | None = Field(None, max_length=50)
    marks: int | None = Field(None, ge=0, le=100)
