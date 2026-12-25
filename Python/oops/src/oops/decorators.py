# @property allows a method to behave like an attribute
class Student:
    school = "ABC School"
    
    def __init__(self, name, marks=0, total=100):
        self.name = name
        self.marks = marks
        self.total = total

    # Percentage will be calculated automatically
    @property
    def percentage(self):
        return (self.marks / self.total) * 100
    
    # @classmethod vs @staticmethod
    # class method: Works with the class itself using cls
    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school
        
    # Static method: Doesn't need self or cls. It's a utility function logically related to the class
    @staticmethod
    def is_passed(marks):
        return marks >= 40
    
student = Student("Trupti", 450, 500)
print(student.percentage)

s1 = Student("Shweta")
s2 = Student("Kadambari")

Student.change_school("XYZ School")

print(s1.school)
print(s2.school)

print(Student.is_passed(80))
print(Student.is_passed(30))

# setter for @property
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
   
    @property
    def fahrenheit(self):
        return (self.celsius * 9/5) + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5/9
        
temp = Temperature(25)
print(temp.fahrenheit)

temp.fahrenheit = 100
print(temp.celsius)
