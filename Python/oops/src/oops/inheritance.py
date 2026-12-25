# Employee is the parent class
# Developer and Manager are child classes
# Both children inherit name and salary
# Both override calculate_bonus(), This is method overriding

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        
    def calculate_bonus(self):
        return self.salary * 0.05
    
class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.15
    
class Manager(Employee):
    def calculate_bonus(self):
        return self.salary * 0.20
    
dev = Developer("Trupti", 50000)
manager = Manager("Shweta", 80000)

print(dev.name)
print(dev.calculate_bonus())

print(manager.name)
print(manager.calculate_bonus())
