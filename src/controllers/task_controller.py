from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.database.database import get_db
from src.schemas.task_schema import (
    TaskCreate,
    TaskUpdate,
    TaskResponse
)
from src.services.task_service import TaskService
from src.utils.security import get_current_user


router = APIRouter(
    tags=["Tasks"]
)


@router.post(
    "/api/projects/{project_id}/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    project_id: int,
    request: TaskCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return TaskService(db).create_task(
        project_id,
        request,
        current_user
    )


@router.get(
    "/api/projects/{project_id}/tasks",
    response_model=List[TaskResponse]
)
def list_tasks(
    project_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return TaskService(db).list_tasks(
        project_id,
        current_user
    )


@router.get(
    "/api/tasks/{task_id}",
    response_model=TaskResponse
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return TaskService(db).get_task(
        task_id,
        current_user
    )


@router.put(
    "/api/tasks/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id: int,
    request: TaskUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return TaskService(db).update_task(
        task_id,
        request,
        current_user
    )


@router.delete(
    "/api/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    TaskService(db).delete_task(
        task_id,
        current_user
    )