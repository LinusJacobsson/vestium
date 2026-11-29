from typing import Annotated

from core.dependencies import DBConnection
from fastapi import Depends

from users.repository import UserRepository


def get_user_repository(
    conn: DBConnection,
) -> UserRepository:
    return UserRepository(conn)


UserRepo = Annotated[
    UserRepository,
    Depends(get_user_repository),
]
