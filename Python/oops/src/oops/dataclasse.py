# Suppose you frequently create objects that mainly store data

# without dataclass
class User1:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
user1 = User1("Trupti", 21)

# With Dataclass

from dataclasses import dataclass, field

@dataclass
class User:
    name: str
    age: int = 0
    # Why default_factory=list?
    # Because every object gets its own independent list.
    # If you used a shared mutable default, different users could accidentally share the same list.
    skills: list[str] = field(default_factory=list)
    
user = User("Trupti", 21)
print(user)

# Python automatically generates:
# __init__(), __repr__(), __eq__()

user2 = User("Shweta", 22)
user3 = User("Kadambari", 23)

user2.skills.append("Python")

print(user2.skills)
print(user3.skills)