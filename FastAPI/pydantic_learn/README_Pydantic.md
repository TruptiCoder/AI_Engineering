# Pydantic Notes

A practical reference for Pydantic v2: models, parsing, validation,
constraints, nested data, serialization, custom validators, and FastAPI
usage.

> Pydantic validates data at runtime using Python type annotations.
> These notes use Pydantic v2 APIs such as `model_dump()` and
> `@field_validator`.

## 1. What is Pydantic?

Pydantic is a Python library for parsing and validating data using type
annotations.

It is useful when data enters an application from an API request,
configuration file, database, message queue, or external service.

Pydantic can: - Check whether input conforms to a model. - Convert
compatible input values to declared types (coercion, unless strict
behavior is configured). - Enforce constraints such as minimum values or
string lengths. - Validate nested structures. - Serialize models into
Python data structures or JSON.

Pydantic is not a replacement for Python type hints. Type hints describe
expected types; Pydantic actively validates data at runtime.

## 2. Install and import

``` bash
uv add pydantic
```

``` python
from pydantic import BaseModel, Field
```

Check the installed version:

``` bash
uv run python -c "import pydantic; print(pydantic.__version__)"
```

These notes target Pydantic v2. Some APIs differ from Pydantic v1.

## 3. Your first model: `BaseModel`

A model is a class that inherits from `BaseModel`.

``` python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    marks: float

student = Student(name="Alice", age="20", marks="85.5")

print(student)
print(type(student.age))    # <class 'int'>
print(type(student.marks))  # <class 'float'>
```

Pydantic validates the input when the model is instantiated. In its
default lax mode, it converts compatible values when possible. For
example, `"20"` can be converted to `20`.

If an input cannot be validated or converted, Pydantic raises
`ValidationError`.

A `BaseModel` also provides model inspection, configuration, nested
model support, and serialization methods.

## 4. Required fields, defaults, and nullable fields

This distinction is essential.

``` python
class User(BaseModel):
    name: str
    age: int | None
    email: str | None = None
    city: str = "Pune"
```

  Declaration                     Required?   Can value be `None`?
  ----------------------------- ----------- ----------------------
  `name: str`                           Yes                     No
  `age: int \| None`                    Yes                    Yes
  `email: str \| None = None`            No                    Yes
  `city: str = "Pune"`                   No                     No

-   `str | None` means the value may be a string or `None`.
-   A default value makes a field omittable.
-   `Optional[str]` is another way to write `str | None`; it does not,
    by itself, provide a default.
-   In Pydantic v2, `field: str | None` is still required unless a
    default is supplied.

## 5. Field constraints with `Field`

Use `Field()` to attach metadata, defaults, descriptions, and validation
constraints.

``` python
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(min_length=3, max_length=20)
    price: float = Field(gt=0)
    quantity: int = Field(ge=1, le=100)
```

### Common numeric constraints

  Constraint        Meaning
  ----------------- ----------------------------
  `gt=0`            Greater than 0
  `ge=0`            Greater than or equal to 0
  `lt=100`          Less than 100
  `le=100`          Less than or equal to 100
  `multiple_of=5`   Must be a multiple of 5

### Common string constraints

  Constraint         Meaning
  ------------------ ---------------------------------
  `min_length=3`     At least 3 characters
  `max_length=20`    At most 20 characters
  `pattern=r"..."`   Must match a regular expression

Example for a six-digit pincode:

``` python
pincode: str = Field(pattern=r"^\d{6}$")
```

A validation failure raises `pydantic.ValidationError`. The error
includes details about which input fields failed and why.

### Required fields and `Field(...)`

``` python
student_id: str = Field(...)
```

The ellipsis means the field is required. For a simple required field,
`student_id: str` is sufficient and usually clearer.

## 6. Nested models

A model can use another model as a field type.

``` python
class Address(BaseModel):
    city: str
    pincode: str

class Student(BaseModel):
    name: str
    address: Address

student = Student(
    name="Alice",
    address={"city": "Pune", "pincode": "411001"}
)

print(student.address.city)
```

Pydantic validates the nested dictionary and constructs an `Address`
instance.

Nested models are useful for structured API payloads and reusable data
shapes.

## 7. Collections of models and constrained collections

``` python
class Course(BaseModel):
    title: str

class Student(BaseModel):
    name: str
    courses: list[Course]
```

Pydantic validates each item in the list as a `Course`.

You can constrain collections too:

``` python
from pydantic import BaseModel, Field

class Exam(BaseModel):
    marks: list[int] = Field(min_length=1, max_length=10)
```

Learn the difference between validating the collection itself and
validating each item. `Annotated` is useful for reusable item-level
constraints.

## 8. Serialization: `model_dump()` and `model_dump_json()`

``` python
class Employee(BaseModel):
    name: str
    salary: float

employee = Employee(name="John", salary=50000)

python_data = employee.model_dump()
json_text = employee.model_dump_json()

print(type(python_data))  # dict
print(type(json_text))    # str
```

-   `model_dump()` returns a Python dictionary by default.
-   `model_dump_json()` returns a JSON string.
-   Nested models are recursively converted during serialization.

Useful options include:

``` python
employee.model_dump(exclude={"salary"})
employee.model_dump(exclude_none=True)
employee.model_dump(exclude_unset=True)
employee.model_dump_json(indent=2)
```

Understand these distinctions: - `exclude_unset=True`: omit fields that
were not explicitly set. - `exclude_defaults=True`: omit fields equal to
their defaults. - `exclude_none=True`: omit fields whose values are
`None`.

Serialization is useful when returning API responses, writing data to
files, or sending data to another service.

## 9. Validation from Python objects and JSON

Pydantic v2 provides multiple entry points:

``` python
class User(BaseModel):
    name: str
    age: int

user = User(name="Alice", age=20)

same_user = User.model_validate({"name": "Bob", "age": 25})
from_json = User.model_validate_json('{"name": "Carol", "age": 30}')
```

-   `User(...)` constructs a model from keyword arguments.
-   `model_validate()` validates a Python object, commonly a dictionary.
-   `model_validate_json()` validates JSON input directly.

These are useful when data comes from different sources.

## 10. Custom field validation: `@field_validator`

Use a field validator when a rule concerns one field.

``` python
from pydantic import BaseModel, field_validator

class User(BaseModel):
    email: str

    @field_validator("email")
    @classmethod
    def lowercase_email(cls, value: str) -> str:
        return value.lower()
```

The validator receives the field value and must return the value to
store. It can also raise `ValueError`, `TypeError`, or an appropriate
validation exception when input is invalid.

A validator can be used to normalize or reject values. Do not confuse
normalization (changing a value) with validation (checking whether a
value is acceptable).

### Validator modes

Common modes include: - `after` (default): validate after Pydantic's
normal parsing and validation for the field. - `before`: inspect or
transform raw input before normal validation. - `plain`: take over
validation for the field; Pydantic's normal validation is not run
afterward. - `wrap`: wrap the normal validation process.

Start with `after` for most straightforward custom rules. Use `before`
when the raw input shape needs preprocessing.

## 11. Model-level validation: `@model_validator`

Use a model validator when a rule depends on multiple fields or the
whole model.

Example: an end date must be later than a start date.

``` python
from datetime import date
from pydantic import BaseModel, model_validator

class Booking(BaseModel):
    start_date: date
    end_date: date

    @model_validator(mode="after")
    def check_date_order(self):
        if self.end_date <= self.start_date:
            raise ValueError("end_date must be after start_date")
        return self
```

-   `mode="after"` receives the validated model instance and should
    return it.
-   `mode="before"` receives raw input data, often a dictionary, before
    field validation.
-   Model validators are useful for cross-field rules such as password
    confirmation or date ranges.

## 12. `Annotated` and reusable validation metadata

`Annotated` combines a type with metadata.

``` python
from typing import Annotated
from pydantic import BaseModel, Field

PositivePrice = Annotated[float, Field(gt=0)]

class Product(BaseModel):
    name: str
    price: PositivePrice
```

This lets you define reusable constraints without repeating the same
`Field()` declaration.

It is also useful for constraining collection items:

``` python
Score = Annotated[int, Field(ge=0, le=100)]

class Exam(BaseModel):
    marks: list[Score]
```

## 13. Strict mode and coercion

By default, Pydantic often coerces compatible inputs. Sometimes an API
should reject values that are not already of the expected type.

``` python
from pydantic import BaseModel, ConfigDict

class StrictUser(BaseModel):
    model_config = ConfigDict(strict=True)

    age: int
```

With strict validation, a string such as `"20"` is not accepted as an
integer in the same way it is in lax mode.

Strictness can also be configured for particular validation calls or
fields. Learn when coercion is convenient and when strict input handling
is safer.

## 14. Model configuration

Configure model behavior with `ConfigDict`.

``` python
from pydantic import BaseModel, ConfigDict

class User(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    name: str
```

Useful settings: - `extra="ignore"`: ignore unknown input fields
(default behavior). - `extra="forbid"`: reject unknown input fields. -
`extra="allow"`: retain extra input fields. -
`str_strip_whitespace=True`: strip leading/trailing whitespace from
strings. - `strict=True`: enable strict validation behavior.

Choose configuration intentionally based on the API contract.

## 15. Useful Pydantic types and patterns

Learn these as you build more realistic APIs: - `EmailStr` for email
validation (requires the optional email dependency). - `AnyUrl` and URL
types for URL validation. - `UUID`, `datetime`, `date`, and `Decimal`. -
`Literal` for a fixed set of allowed values. - `Enum` for named
choices. - `SecretStr` for handling secret-like values. -
`Field(default_factory=list)` for a fresh mutable default per model
instance. - Aliases for mapping external field names to Python-friendly
names. - Discriminated unions for payloads with multiple possible
shapes.

Example:

``` python
from pydantic import BaseModel, Field

class Team(BaseModel):
    members: list[str] = Field(default_factory=list)
```

Prefer `default_factory` for mutable defaults when you need a new list
or dictionary for each instance.

## 16. Pydantic with FastAPI

FastAPI uses Pydantic models to parse and validate request bodies and to
describe API schemas.

``` python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class StudentCreate(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=60)

@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student received",
        "student": student.model_dump()
    }
```

When a client sends a request: 1. FastAPI reads the request body. 2.
Pydantic validates and parses it using `StudentCreate`. 3. If valid, the
endpoint receives a model instance. 4. If invalid, FastAPI returns a
structured validation response (normally HTTP 422). 5. The endpoint can
use the validated values.

Learn the distinction between: - Path parameters: values in the URL
path. - Query parameters: values after `?` in the URL. - Request body:
structured data commonly represented by a Pydantic model. - Response
models: schemas used to validate/filter/serialize returned data.

Use separate models when appropriate, such as `StudentCreate`,
`StudentUpdate`, and `StudentResponse`. Do not expose sensitive fields
in response models.

## 17. Common mistakes to avoid

1.  Assuming `str | None` means a field can be omitted. It only allows
    `None`; a default is needed to make it non-required.
2.  Assuming Python type hints validate data automatically. They do not;
    Pydantic performs runtime validation.
3.  Treating every validation failure as a generic runtime error. Catch
    `ValidationError` when validating directly in Python.
4.  Using `gt=18` when the requirement is 18 or older. Use `ge=18`.
5.  Using `int` for identifiers such as pincodes when leading zeros or
    exact formatting matter.
6.  Forgetting to return the transformed value from a field validator.
7.  Using a field validator for a rule that depends on multiple fields;
    consider `model_validator`.
8.  Confusing a Python dictionary from `model_dump()` with a JSON string
    from `model_dump_json()`.
9.  Using a mutable default directly in ordinary Python function
    arguments. For model collection defaults, use `default_factory`.
10. Assuming every string can be converted to every numeric type.
    Invalid conversions produce validation errors.

## 18. Assessment topics: covered and next to learn

### Covered in our test and coding challenge

-   [x] What Pydantic is and why it is used
-   [x] `BaseModel`
-   [x] Basic type parsing and coercion
-   [x] Required fields and default values
-   [x] Nullable fields (`T | None`)
-   [x] `Field()` constraints
-   [x] `gt`, `ge`, `lt`, `le`
-   [x] `min_length` and `max_length`
-   [x] Nested models
-   [x] `model_dump()` and `model_dump_json()`
-   [x] `ValidationError`
-   [x] Basic FastAPI request-validation use case

### Learn next

-   [ ] `@field_validator` and validator modes
-   [ ] `@model_validator` and cross-field validation
-   [ ] `Annotated` and reusable constraints
-   [ ] `model_validate()` and `model_validate_json()`
-   [ ] Strict mode and coercion behavior
-   [ ] `ConfigDict` and extra fields
-   [ ] `default_factory`
-   [ ] Lists of nested models and collection constraints
-   [ ] Built-in special types (`EmailStr`, `UUID`, `datetime`,
    `Decimal`, `Enum`)
-   [ ] Aliases and serialization options
-   [ ] Discriminated unions
-   [ ] Pydantic settings and environment-based configuration
-   [ ] FastAPI request models, response models, and error handling
-   [ ] Testing Pydantic models with pytest

## 19. Practice exercises

1.  **Student model:** validate a student's name, age, email, marks, and
    nested address.
2.  **Email normalization:** strip whitespace and lowercase email values
    using `@field_validator`.
3.  **Password confirmation:** use `@model_validator` to ensure two
    password fields match.
4.  **Product catalog:** validate a list of products, positive prices,
    and stock quantities.
5.  **Booking model:** ensure the end date is later than the start date.
6.  **Strict API input:** compare normal coercion with strict
    validation.
7.  **FastAPI CRUD:** create, read, update, and delete students using
    separate request and response models.

For every exercise, test valid input, invalid input, missing fields,
`None`, boundary values, and unexpected extra fields.
