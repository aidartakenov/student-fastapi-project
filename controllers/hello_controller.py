from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def hello_world():
    return "This is the first FastAPI page!"