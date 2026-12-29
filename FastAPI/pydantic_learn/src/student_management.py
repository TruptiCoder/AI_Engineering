from pydantic import BaseModel, Field, ValidationError, field_validator

class Address(BaseModel):
    city: str = Field(min_length=2)
    # r marks as raw string, ^ start of string $ is end of string and \d{6} is exactly 6 digits
    pincode: str = Field(pattern=r'^\d{6}$')
    
class Student(BaseModel):
    student_id: str
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=60)
    email: str
    marks: list[int]
    is_active: bool = True
    address: Address
    
    @field_validator('email')
    @classmethod
    def lowercase_email(cls, value: str) -> str:
        return value.lower()
   
address = Address(city="Pune", pincode="442312")    
student = Student(student_id="S001",
              name="Trupti",
              age=21,
              email="trupti@example.com",
              marks=[90, 92, 88, 95],
              address=address)
print(student)
print(student.name)
print(student.address.city)
student_dict = student.model_dump()
student_json = student.model_dump_json()

try:
    faulty_student = Student(student_id='S002',
                            name='Shweta',
                            age=15,
                            email='shweta@example.com',
                            marks=[80, 90, 95, 97],
                            address={
                                'city': 'Nagpur', 'pincode': "447812"
                            })
    print(faulty_student)
except ValidationError as e:
    print(e)
