from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from src.database.database import get_db
from src.models.user import User
from src.schemas.project_schema import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse
)
from src.services.project_service import ProjectService
from src.utils.security import get_current_user

router = APIRouter(
    prefix="/api/projects",
    tags=["Projects"]
)


@router.post(
    "",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_project(
    request: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = ProjectService(db)

    return service.create_project(
        request,
        current_user.id
    )


@router.get(
    "",
    response_model=list[ProjectResponse]
)
def get_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = ProjectService(db)

    return service.get_projects(current_user.id)


@router.get(
    "/{project_id}",
    response_model=ProjectResponse
)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = ProjectService(db)

    return service.get_project(
        project_id,
        current_user.id
    )


@router.put(
    "/{project_id}",
    response_model=ProjectResponse
)
def update_project(
    project_id: int,
    request: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = ProjectService(db)

    return service.update_project(
        project_id,
        request,
        current_user.id
    )


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = ProjectService(db)

    service.delete_project(
        project_id,
        current_user.id
    )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )