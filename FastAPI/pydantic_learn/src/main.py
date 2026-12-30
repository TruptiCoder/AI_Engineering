from pydantic import BaseModel, Field, EmailStr, field_validator, computed_field
import json

# Without pydantic
bad_student = {
    'name': '',
    'age': "Twenty",
    'marks': 150,
    'email': "not-an-email",
}
print(bad_student)

# With pydantic
class SimpleStudent(BaseModel): # Pydantic model
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(le=120, ge=0)
    marks: int = Field(..., le=100, ge=0)
    course: str = Field("Python")
    phone: str | None = Field(None)
    
s = SimpleStudent(name='Arav Sharma', age="21", marks=80)
print(s)

# For emails
class EmailStudent(BaseModel):
    name: str
    email: EmailStr
    
s1 = EmailStudent(name='Trupti', email="trupti@example.com")
print(s1)

# field_validator and computed_field
class Student(BaseModel):
    id: str = Field(...)
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., le=100, ge=0)
    course: str = Field(..., max_length=50)
    marks: int = Field(..., ge=0, le=100)
    email: EmailStr
    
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
    
s2 = Student(id='S006',
             name='aarav sharma',
             age=21,
             course='Python',
             marks=88,
             email='aarav@sharma.com')
print(s2)

# model_dump
print(type(s2)) # <class '__main__.Student'>

s2_dict = s2.model_dump()
print(type(s2_dict)) # <class 'dict'>
print(s2_dict)

# validation of objects
print('----------Validation of objects-----------')
with open('students.json', 'r') as file:
    raw = json.load(file)

for student_id, info in raw.items():
    # **info means unpacking object
    s = Student(id = student_id, **info)
    Student.model_validate(s)
    print(f'Validation of {student_id} done. Grade: {s.grade}')
