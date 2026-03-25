from fastapi import APIRouter
from models.student import Student

router = APIRouter()

students = [
    Student(id=1, name="John", age=18),
    Student(id=2, name="Jane", age=19),
    Student(id=3, name="Bob", age=20),
]

@router.get("/students")
def get_students():
    return students
