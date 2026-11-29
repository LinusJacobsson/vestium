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
