from src.models.project import Project


class ProjectRepository:

    def __init__(self, db):

        self.db = db

    def create(self, project: Project):
        try:

            self.db.add(project)

            self.db.commit()

            self.db.refresh(project)

            return project

        except Exception:

            self.db.rollback()

            raise

    def get_all_by_owner(self, owner_id: int):

        return (
            self.db.query(Project)
            .filter(Project.owner_id == owner_id)
            .all()
        )

    def get_by_id(self, project_id: int):

        return (
            self.db.query(Project)
            .filter(Project.id == project_id)
            .first()
        )

    def update(self):

        self.db.commit()

    def delete(self, project: Project):

        self.db.delete(project)

        self.db.commit()