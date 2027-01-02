from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.middleware.cors import CORSMiddleware
import json
import math
from src.models import Student, StudentUpdate

app = FastAPI(
    title="FastAPI Basics",
    description="A beginner project to understand FastAPI endpoints."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True, # Allow cookies
    allow_headers=['*'], # Authorization allow
    allow_methods=['*']
)

@app.get('/')
def home():
    '''Return a welcome message for the home page.'''
    return {'message': 'This is home page'}

@app.get(
    '/hello',
    summary='Hello endpoint',
    description= 'Returns a simple greeting message.'
)
def hello():
    return {'message': "This is hello page"}

@app.get('/students')
def show_students():
    '''Returns all the students.'''
    return load_data('students.json')

@app.get('/students/{student_id}')
def get_student(student_id: str = Path(..., description='Unique ID of student', examples=['S001'])):
    '''
    Returns details of specific student using it's ID
    Args:
        student_id: ID of student (path parameter)
    Returns:
        Data of specific student with specified ID
    '''
    students = load_data('students.json')
    try:
        return students[student_id]
    except(KeyError):
        raise HTTPException(404, f"Student wit ID {student_id} Not found!")

def load_data(filename: str):
    '''
    Returns data from data folder
    Args:
        filename: Name of the file   
    Returns:
        Content of the file
    '''
    try:
        with open(f'data/{filename}') as f:
            data = json.load(f)
            return data
    except(FileNotFoundError):
        raise HTTPException(404, "File does not exist!")
    except(Exception):
        raise HTTPException(500, 'Some error occured in server!')

@app.get('/filter')
def filter_students(course: str = Query(None)):
    '''
    Filter students by different parameters
    Args:
        course: name of the course default is None
    Returns:
        Students filtered by specific course
    '''
    data = load_data('students.json')
    filtered = {}
    
    if not course:
        return data
    
    for student_id, info in data.items():
        if info['course'].lower() == course.lower():
            filtered[student_id] = info
    
    if(len(filtered) == 0):
        raise HTTPException(404, f'No students found for course {course}')
    return filtered

def students_to_list(data: json):
    '''Converts students object into a list'''
    students = []
    for student_id, info in data.items():
        info['id'] = student_id
        students.append(info)
    return students

SORT_FIELDS = ['marks', 'age', 'name']
SORT_ORDER = ['asc', 'desc']

@app.get('/sort')
def sort_students(
    sort_by: str = Query('marks'),
    order: str = Query('asc')
):
    '''
    Sorts by fields like marks, age, name and order
    Args:
        sort_by: field to be sorted by
        order: order like asc or dsc
    Returns:
        students sorted and ordered by specific field
    '''
    if sort_by not in SORT_FIELDS:
        raise HTTPException(400, f"Invalid sort by {sort_by}, Choose from {SORT_FIELDS}")
    
    if order not in SORT_ORDER:
        raise HTTPException(400, f"Invalid order {order}, Choose from {SORT_ORDER}")
    
    data = load_data('students.json')
    students = students_to_list(data)
    reverse = order == 'desc'
    
    sorted_students = sorted(students, key=lambda s: s[sort_by], reverse=reverse)
    
    return sorted_students
        
@app.get('/paginate')        
def get_students(
    page: int = Query(0, ge=1),
    limit: int = Query(2, ge=1, le=100)
):
    data = load_data('students.json')
    students = students_to_list(data)
    start = (page - 1) * limit
    end = start + limit
    total_students = len(students)
    total_pages = math.ceil(total_students / limit)
    
    if page > total_pages:
        raise HTTPException(400, f"page cannot be greater that {total_pages}")
    
    return {
        'total_students': total_students,
        'total_pages': total_pages,
        'page': page,
        'limit': limit,
        'data': students[start:end]
    }

def save_data(file_name: str, data: json) -> bool:
    '''
    Saves the data to the json file
    Args:
        file_name: name of the file eg. students.json
        data: data which needs to be store (a dictionary)
    Returns:
        True if saved else false
    '''
    try:
        with open(f'data/{file_name}', 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except(Exception):
        return False
    
@app.post('/create', status_code=201)
def create_student(student: Student):
    '''
    Create a new student
    Args:
        student: data of the student
    '''
    data = load_data('students.json')
    
    if student.id in data:
        raise HTTPException(400, f'Student with id {student.id} already exist.')
    
    data[student.id] = student.model_dump(exclude='id, grade')
    if save_data('students.json', data):
        return {
            'message': 'Student created successfully.',
            'student': student
        }
    else:
        raise HTTPException(500, "Student is not created! Try again!")

@app.put('/update/{student_id}')
def update_student(
    student_update: StudentUpdate,
    student_id: str = Path(...)
):
    data = load_data('students.json')
    
    if student_id not in data:
        raise HTTPException(404, f"Student with ID {student_id} not found")
    
    existing = data[student_id]
    update = student_update.model_dump(exclude_unset=True)
    print(update)
    for key, value in update.items():
            existing[key] = value

    student = Student(id=student_id, **existing)
    data[student_id] = student.model_dump(exclude=['id', 'grade'])

    if save_data('students.json', data):
        return {
            'message': "Student updated successfully",
            'updated_student': student
        }
    else:
        raise HTTPException(500, 'Student could not be updated! Try again!')

@app.delete('/delete/{student_id}')
def delete_student(student_id: str):
    data = load_data('students.json')
    
    if student_id not in data:
        raise HTTPException (404, f'Student with ID {student_id} not found!')
    
    student = data[student_id]
    del data[student_id]
    if save_data('students.json', data):
        return {
            'message': "Student deleted successfully",
            'deleted_student': student
        }
    else:
        raise HTTPException(500, 'Student could not be updated! Try again!')
