from fastapi import FastAPI

from src.controllers.auth_controller import router as auth_router
from src.controllers.user_controller import router as user_router
from src.controllers.project_controller import router as project_router
from src.controllers.task_controller import router as task_router
from src.exceptions.handlers import register_exception_handlers

app = FastAPI()

register_exception_handlers(app)

app.include_router(auth_router)

app.include_router(user_router)

app.include_router(project_router)

app.include_router(task_router)


@app.get("/")
def root():

    return {

        "message": "Project Management API"

    }