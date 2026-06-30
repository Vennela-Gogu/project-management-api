from fastapi import HTTPException, status

from src.models.task import Task

from src.repositories.project_repository import ProjectRepository
from src.repositories.task_repository import TaskRepository


class TaskService:

    def __init__(self, db):

        self.project_repo = ProjectRepository(db)

        self.task_repo = TaskRepository(db)

    def create_task(self, project_id, task_data, current_user):

        project = self.project_repo.get_by_id(project_id)

        if not project:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found."
            )

        if project.owner_id != current_user.id:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied."
            )

        task = Task(

            title=task_data.title,

            description=task_data.description,

            status=task_data.status,

            due_date=task_data.due_date,

            project_id=project.id

        )

        return self.task_repo.create(task)

    def list_tasks(self, project_id, current_user):

        project = self.project_repo.get_by_id(project_id)

        if not project:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found."
            )

        if project.owner_id != current_user.id:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied."
            )

        return self.task_repo.get_by_project(project_id)

    def get_task(self, task_id, current_user):

        task = self.task_repo.get_by_id(task_id)

        if not task:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found."
            )

        project = self.project_repo.get_by_id(task.project_id)

        if project.owner_id != current_user.id:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied."
            )

        return task

    def update_task(self, task_id, task_data, current_user):

        task = self.get_task(task_id, current_user)

        update_data = task_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():

            setattr(task, key, value)

        self.task_repo.update()

        return task

    def delete_task(self, task_id, current_user):

        task = self.get_task(task_id, current_user)

        self.task_repo.delete(task)