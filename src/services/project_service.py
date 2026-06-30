from fastapi import HTTPException, status

from src.models.project import Project
from src.repositories.project_repository import ProjectRepository


class ProjectService:

    def __init__(self, db):

        self.project_repo = ProjectRepository(db)

    def create_project(
        self,
        project_data,
        owner_id: int
    ):

        project = Project(

            name=project_data.name,

            description=project_data.description,

            owner_id=owner_id

        )

        return self.project_repo.create(project)

    def get_projects(
        self,
        owner_id: int
    ):

        return self.project_repo.get_all_by_owner(owner_id)

    def get_project(
        self,
        project_id: int,
        owner_id: int
    ):

        project = self.project_repo.get_by_id(project_id)

        if project is None:

            raise HTTPException(

                status_code=status.HTTP_404_NOT_FOUND,

                detail="Project not found."

            )

        if project.owner_id != owner_id:

            raise HTTPException(

                status_code=status.HTTP_403_FORBIDDEN,

                detail="Not authorized."

            )

        return project

    def update_project(
        self,
        project_id,
        project_data,
        owner_id
    ):

        project = self.get_project(
            project_id,
            owner_id
        )

        if project_data.name is not None:

            project.name = project_data.name

        if project_data.description is not None:

            project.description = project_data.description

        self.project_repo.update()

        return project

    def delete_project(
        self,
        project_id,
        owner_id
    ):

        project = self.get_project(
            project_id,
            owner_id
        )

        self.project_repo.delete(project)