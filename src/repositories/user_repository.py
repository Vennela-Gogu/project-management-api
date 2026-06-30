from src.models.user import User
from sqlalchemy.exc import IntegrityError


class UserRepository:

    def __init__(self, db):

        self.db = db

    def get_by_email(self, email: str):

        return (
            self.db.query(User)
            .filter(User.email == email)
            .first()
        )

    def get_by_id(self, user_id: int):

        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def create_user(self, user):

        try:

            self.db.add(user)

            self.db.commit()

            self.db.refresh(user)

            return user

        except IntegrityError:

            self.db.rollback()

            raise