from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.database import SessionDep
from app.users import service
from app.users.dependencies import get_user_or_404
from app.users.models import User
from app.users.schemas import UserCreate, UserRead, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])

UserDep = Annotated[User, Depends(get_user_or_404)]


@router.get("/", response_model=list[UserRead])
async def list_users(session: SessionDep):
    return await service.get_users(session)


@router.post("/", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, session: SessionDep):
    return await service.create_user(session, data)


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user: UserDep):
    return user


@router.patch("/{user_id}", response_model=UserRead)
async def update_user(user: UserDep, data: UserUpdate, session: SessionDep):
    return await service.update_user(session, user, data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user: UserDep, session: SessionDep):
    await service.delete_user(session, user)
