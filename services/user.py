from fastapi import Depends, HTTPException

from core.security import create_access_token, verify_password
from repositories import UserRepository
from schemas import AccessTokenSchema, UserLoginSchema, UserRegistrationSchema


class UserService:
    def __init__(self, repository: UserRepository = Depends()):
        self.repo = repository

    def create_user(self, user: UserRegistrationSchema):
        if self.repo.get_by_username(user.username):
            raise HTTPException(status_code=400, detail="Пользователь уже существует")

        if self.repo.get_by_email(user.email):
            raise HTTPException(status_code=400, detail="Пользователь уже существует")

        return self.repo.create(user)

    def get_user_by_username(self, username: str):
        db_user = self.repo.get_by_username(username)
        if not db_user:
            raise HTTPException(status_code=404, detail="Пользователь не существует")

        return db_user

    def authenticate_user(self, credentials: UserLoginSchema) -> AccessTokenSchema:
        db_user = self.get_user_by_username(credentials.username)

        if not verify_password(credentials.password, db_user.hashed_password):
            raise HTTPException(status_code=401, detail="Не верные данные для входа")

        token = create_access_token({
            "sub": db_user.username,
        })

        return AccessTokenSchema(access_token=token, token_type="bearer")
