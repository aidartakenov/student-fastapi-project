from  pydantic import BaseModel

#In Py we don't need getter and setters,
#insted of them we use BaseModel
class Student(BaseModel):
    id: int
    name: str
    age: int