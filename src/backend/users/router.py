from fastapi import APIRouter

from .dependencies import UserRepo
from .models import CreateUserRequest, UserResponse

router = APIRouter()


@router.post("/create-user")
def create_user(
    create_request: CreateUserRequest, user_repository: UserRepo
) -> UserResponse:
    created_user = user_repository.create_user(create_request=create_request)
    return created_user


@router.get("/get-users")
def get_users(user_repository: UserRepo) -> list[UserResponse]:
    return user_repository.get_users()


@router.get("/get-user/{id}")
def get_user(user_repository: UserRepo, id: str) -> UserResponse | None:
    return user_repository.get_user(user_id=id)


@router.post("/delete-user/{id}")
def delete_user(user_repository: UserRepo, id: str) -> None:
    return user_repository.delete_user(user_id=id)
