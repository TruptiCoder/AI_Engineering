from fastapi import FastAPI
import json

app = FastAPI(
    title="FastAPI Basics",
    description="A beginner project to understand FastAPI endpoints."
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
def get_student(student_id: str):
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
        return {'message': 'Student not found'}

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
        return {'message': "File does not exist!"}
    except(Exception):
        return {'message': 'Some error occured in server!'}
