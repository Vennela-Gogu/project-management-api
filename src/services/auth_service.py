from fastapi import HTTPException, status

from src.models.user import User

from src.repositories.user_repository import UserRepository

from src.utils.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self, db):

        self.user_repo = UserRepository(db)

    def register(self, email, password):

        existing_user = self.user_repo.get_by_email(email)

        if existing_user:

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered."
            )

        user = User(

            email=email,

            password_hash=hash_password(password)

        )

        return self.user_repo.create_user(user)

    def login(self, email, password):

        user = self.user_repo.get_by_email(email)

        if not user:

            raise HTTPException(

                status_code=status.HTTP_401_UNAUTHORIZED,

                detail="Invalid email or password."

            )

        if not verify_password(
            password,
            user.password_hash
        ):

            raise HTTPException(

                status_code=status.HTTP_401_UNAUTHORIZED,

                detail="Invalid email or password."

            )

        token = create_access_token(

            {
                "sub": str(user.id)
            }

        )

        return {

            "access_token": token,

            "token_type": "bearer"

        }