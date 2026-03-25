from fastapi import FastAPI
from controllers.student_controller import router as student_router
from controllers.hello_controller import router as hello_controller
app = FastAPI()
app.include_router(student_router)
app.include_router(hello_controller)