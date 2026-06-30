from src.models.task import Task


class TaskRepository:

    def __init__(self, db):

        self.db = db

    def create(self, task):
        try:


            self.db.add(task)

            self.db.commit()

            self.db.refresh(task)

            return task

        except Exception:

            self.db.rollback()

            raise

    def get_by_id(self, task_id):

        return (
            self.db.query(Task)
            .filter(Task.id == task_id)
            .first()
        )

    def get_by_project(self, project_id):

        return (
            self.db.query(Task)
            .filter(Task.project_id == project_id)
            .all()
        )

    def update(self):

        self.db.commit()

    def delete(self, task):

        self.db.delete(task)

        self.db.commit()