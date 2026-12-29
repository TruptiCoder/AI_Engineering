# Python Notes

A practical reference for Python fundamentals, data structures,
functions, OOP, exceptions, file handling, and topics worth learning
next.

> These notes use modern Python 3 syntax. Examples are designed to be
> run and modified.

## 1. Python basics

### Variables and types

Python is dynamically typed: a variable name refers to an object, and
its type is determined at runtime.

``` python
name = "Alice"       # str
age = 20             # int
height = 1.65        # float
is_active = True     # bool
nothing = None       # NoneType
```

Check a type with `type(value)` and test a type with
`isinstance(value, SomeType)`.

``` python
isinstance(age, int)  # True
```

Python is strongly typed: it does not generally combine unrelated types
implicitly.

### Equality vs identity

-   `==` checks whether two objects have equal values.
-   `is` checks whether two references point to the exact same object.
-   Use `is None` when checking for `None`.

``` python
a = [1, 2]
b = [1, 2]
c = a

a == b  # True
a is b  # False
a is c  # True
```

## 2. Core data structures

  -------------------------------------------------------------------------------
  Type           Ordered?            Mutable?       Allows         Typical use
                                                    duplicates?    
  -------------- ------------------- -------------- -------------- --------------
  `list`         Yes                 Yes            Yes            Changeable
                                                                   sequence

  `tuple`        Yes                 No             Yes            Fixed sequence

  `set`          No guaranteed       Yes            No             Unique values
                 positional order                                  and set
                                                                   operations

  `dict`         Insertion-ordered   Yes            Keys are       Key-value
                                                    unique         lookup
  -------------------------------------------------------------------------------

### Lists

``` python
numbers = [1, 2, 3]
numbers.append(4)
numbers.extend([5, 6])
numbers.remove(2)
last = numbers.pop()
```

Lists are mutable. Assignment does not copy a list; it creates another
reference to the same object.

``` python
x = [1, 2]
y = x
y.append(3)
print(x)  # [1, 2, 3]
```

Make a shallow copy with `x.copy()` or `x[:]`. Nested mutable objects
are still shared in a shallow copy.

### Tuples

``` python
point = (10, 20)
x, y = point  # unpacking
```

A tuple cannot have its items reassigned, although it can contain
mutable objects whose contents may change.

### Sets

``` python
unique_numbers = {1, 2, 2, 3}  # {1, 2, 3}
unique_numbers.add(4)
```

Useful operations: `a | b` (union), `a & b` (intersection), `a - b`
(difference).

### Dictionaries

``` python
student = {"name": "Alice", "age": 20}
student["course"] = "Python"
age = student.get("age")
student.update({"city": "Pune"})
```

-   `d[key]` raises `KeyError` if the key is missing.
-   `d.get(key)` returns `None` by default if the key is missing.
-   `d.get(key, default)` returns the supplied default.

Do not add or remove dictionary keys while iterating over the
dictionary. This can raise
`RuntimeError: dictionary changed size during iteration`.

``` python
for key in list(student):
    if key == "age":
        del student[key]
```

Updating the value of an existing key is generally allowed while
iterating.

## 3. Conditions and loops

``` python
if age >= 18:
    print("Adult")
elif age > 0:
    print("Minor")
else:
    print("Invalid age")

for number in [1, 2, 3]:
    print(number)

for index, value in enumerate(["a", "b"]):
    print(index, value)
```

-   `break` exits the nearest loop.
-   `continue` skips to the next iteration.
-   `pass` is a placeholder that does nothing.
-   `range(start, stop, step)` generates integers up to, but excluding,
    `stop`.

### Comprehensions

``` python
squares = [n * n for n in range(5)]
evens = [n for n in range(10) if n % 2 == 0]
unique_lengths = {len(word) for word in ["cat", "dog", "bird"]}
lookup = {name: len(name) for name in ["Alice", "Bob"]}
```

A list comprehension creates a new list. Use a normal loop when the
logic becomes difficult to read.

## 4. Functions

``` python
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

message = greet("Alice")
```

-   Parameters appear in the function definition; arguments are supplied
    when calling it.
-   A `return` statement sends a value back. A function without an
    explicit return returns `None`.
-   Default values are used when the caller omits an argument.
-   Type hints document expected types and support tools; Python does
    not enforce them automatically at runtime.

### Positional-only and keyword-only parameters

``` python
def create_user(name, /, age, *, active=True):
    ...

create_user("Alice", 20, active=False)
```

-   Parameters before `/` are positional-only.
-   Parameters after `*` are keyword-only.

### `*args` and `**kwargs`

``` python
def inspect_values(*args, **kwargs):
    print(args)    # tuple of extra positional arguments
    print(kwargs)  # dict of extra keyword arguments

inspect_values(1, 2, name="Alice", active=True)
```

Use these when a function needs to accept a variable number of
arguments.

### Mutable default argument trap

Default arguments are evaluated once when the function is defined, not
once per call.

``` python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

Avoid mutable defaults such as `items=[]` unless shared state is
deliberately intended.

### `lambda`, `sorted`, and `zip`

``` python
square = lambda x: x * x
users = [{"name": "Bob", "age": 20}, {"name": "Ana", "age": 18}]
ordered = sorted(users, key=lambda user: (user["age"], user["name"]), reverse=False)

names = ["Ana", "Bob"]
scores = [90, 85]
pairs = list(zip(names, scores))
```

-   `sorted(iterable)` returns a new list.
-   `list.sort()` sorts a list in place and returns `None`.
-   `reverse=True` reverses the sort order; it is not a separate sorting
    key.
-   `zip()` combines corresponding items and stops at the shortest
    iterable by default.
-   `zip(..., strict=True)` (Python 3.10+) raises `ValueError` if
    lengths differ.

## 5. Scope: LEGB

Python looks up a name in this order:

1.  **Local** -- current function.
2.  **Enclosing** -- surrounding function.
3.  **Global** -- module level.
4.  **Built-in** -- built-in names such as `len`.

``` python
count = 0

def increment():
    global count
    count += 1

def make_counter():
    value = 0
    def step():
        nonlocal value
        value += 1
        return value
    return step
```

-   `global` refers to a module-level name.
-   `nonlocal` refers to a name in an enclosing function scope.
-   Avoid shadowing built-ins such as `list`, `str`, or `sum`.

## 6. Modules and packages

A **module** is a Python file. A **package** groups related modules.

``` text
my_project/
├── pyproject.toml
└── src/
    └── my_project/
        ├── __init__.py
        ├── main.py
        └── helpers.py
```

`__init__.py` marks a regular package and can contain package
initialization code or selected public imports. Namespace packages can
exist without it.

``` python
from my_project.helpers import useful_function
```

Prefer clear, predictable imports and avoid running application logic
just because a module is imported.

## 7. Object-oriented programming (OOP)

A class defines a type; an instance is an object created from that
class.

``` python
class Student:
    school = "ABC School"  # class attribute

    def __init__(self, name):
        self.name = name   # instance attribute

s1 = Student("Alice")
s2 = Student("Bob")
```

### Class attributes vs instance attributes

-   A class attribute is stored on the class and can be shared by
    instances.
-   An instance attribute belongs to one particular object.
-   Reading `s1.school` checks the instance first, then its class.
-   Assigning `s1.school = "XYZ"` creates/updates an instance attribute;
    it does not change `Student.school`.

### Inheritance and `super()`

``` python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        print(f"{self.name} barks")
```

`super()` delegates to the next class in the method resolution order
(MRO). It is commonly used to reuse parent initialization and behavior.
If the parent initializer is skipped, attributes it normally creates
will not exist unless the child creates them itself.

### Four common OOP concepts

-   **Encapsulation:** keep data and related behavior together; use
    clear public interfaces.
-   **Inheritance:** derive a class from another class to reuse or
    specialize behavior.
-   **Polymorphism:** different objects respond to the same interface in
    their own way.
-   **Abstraction:** expose essential behavior while hiding
    implementation details.

Also learn instance methods (`self`), class methods (`@classmethod`),
static methods (`@staticmethod`), properties (`@property`), composition,
and MRO.

## 8. Exceptions and error handling

``` python
try:
    result = 10 / 0
except ZeroDivisionError as exc:
    print(f"Cannot divide by zero: {exc}")
else:
    print("No exception occurred")
finally:
    print("Cleanup runs")
```

-   `try`: code that may fail.
-   `except`: handles matching exceptions.
-   `else`: runs if the `try` block completes without an exception.
-   `finally`: runs whether or not an exception occurs; commonly used
    for cleanup.
-   `raise`: raises an exception.

Catch specific exceptions rather than using a broad `except Exception`
without a good reason.

### Custom exceptions

``` python
class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError("Insufficient funds")
    return balance - amount
```

Use custom exceptions when callers need to distinguish a domain-specific
failure from other errors.

## 9. File handling

Use `with` so the file is closed automatically, including when an
exception occurs.

``` python
with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Alice\n")
    file.write("Bob\n")

with open("students.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)  # ['Alice\n', 'Bob\n']
```

### Common file modes

  Mode   Meaning
  ------ ---------------------------------------------------
  `r`    Read; file must exist
  `w`    Write; truncates existing content or creates file
  `a`    Append to end or create file
  `x`    Create new file; fail if it already exists
  `b`    Binary mode modifier, e.g. `rb`
  `+`    Read and write modifier, e.g. `r+`

Useful methods: `read()`, `readline()`, `readlines()`, `write()`, and
iteration over the file object.

For filesystem paths, prefer `pathlib.Path` for modern, readable path
handling.

## 10. Iterables, iterators, and generators

-   An **iterable** can produce an iterator (for example, a list or
    string).
-   An **iterator** produces values one at a time using `next()`.
-   A **generator** is a convenient way to create an iterator, often
    using `yield`.

``` python
def count_up_to(limit):
    number = 1
    while number <= limit:
        yield number
        number += 1

for value in count_up_to(3):
    print(value)
```

Generators are useful for processing large data without building the
entire result in memory.

## 11. Decorators and context managers

A **decorator** wraps a function or class to add behavior.

``` python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def greet(name):
    return f"Hello {name}"
```

`@wraps` preserves useful metadata from the original function.

A **context manager** manages setup and cleanup around a block.
`with open(...)` is a familiar example. Learn to create context managers
with `contextlib.contextmanager` and `__enter__` / `__exit__`.

## 12. Type hints and modern typing

Type hints improve readability, editor support, and static analysis.
They do not validate data by themselves.

``` python
def average(values: list[float]) -> float:
    return sum(values) / len(values)

def find_user(user_id: int) -> str | None:
    ...
```

Learn: - `list[str]`, `dict[str, int]`, `tuple[int, str]` - `str | None`
and `Optional[str]` - `Any` vs `object` - `Literal`, `TypedDict`,
`Protocol` - `TypeVar` and generics - `Callable` - `Annotated` - Static
type checkers such as mypy or Pyright

## 13. Testing, debugging, and code quality

Learn `assert` for simple development checks, but use a test framework
for real tests.

``` python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

Study: - `pytest`, fixtures, parametrization, and mocking. - Debugging
with breakpoints and `pdb`. - Logging with the `logging` module instead
of relying on `print()` in applications. - Formatting and linting with
tools such as Ruff. - Writing docstrings and keeping functions focused.

## 14. Environments, dependencies, and project structure

A virtual environment isolates a project's installed packages. `uv` can
manage environments, dependencies, and project commands.

Typical workflow:

``` bash
uv init
uv add requests
uv run python -m my_project
uv run pytest
```

Understand: - `pyproject.toml` -- project metadata and tool
configuration. - Lock files -- reproducible dependency resolution. -
Development vs runtime dependencies. - Package imports and the `src/`
layout. - Environment variables and secrets (do not commit secrets).

## 15. Suggested learning checklist

### Covered in our assessment and practice

-   [x] Mutable lists and immutable tuples
-   [x] References and mutation
-   [x] Dictionary iteration and mutation
-   [x] `zip()`, `sorted()`, and list comprehensions
-   [x] `*args` and `**kwargs`
-   [x] Mutable default argument behavior
-   [x] LEGB, `global`, and `nonlocal`
-   [x] `__init__.py` and package basics
-   [x] Class vs instance attributes
-   [x] Inheritance and `super()`
-   [x] Exception handling and custom exceptions
-   [x] File modes and `with open()`

### Learn or practice next

-   [ ] Sets and tuple unpacking in more depth
-   [ ] Shallow copy vs deep copy
-   [ ] Iterators and generators
-   [ ] Decorators
-   [ ] Context managers
-   [ ] Properties, class methods, and static methods
-   [ ] Composition, MRO, and multiple inheritance
-   [ ] Type hints and generics
-   [ ] `pathlib`, JSON, CSV, and environment variables
-   [ ] Logging
-   [ ] `pytest`, mocking, and test design
-   [ ] Async programming (`async` / `await`)
-   [ ] Packaging, dependency management, and project structure
-   [ ] Complexity basics and common data structures

## 16. Practice projects

1.  **Student Record Manager:** add, update, delete, search, and persist
    student records in JSON.
2.  **Bank Account:** implement deposits, withdrawals, custom
    exceptions, and transaction history.
3.  **Log Analyzer:** read a log file, count error levels, and summarize
    results.
4.  **CLI Task Manager:** use modules, classes, file persistence, and
    tests.
5.  **API Client:** call an HTTP API, handle errors, and validate
    returned data.

Aim to write tests for normal cases, invalid input, and edge cases for
every project.
