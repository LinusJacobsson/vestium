from core.dependencies import DBConnection

from users.models import CreateUserRequest, UserResponse


class UserRepository:
    def __init__(self, connection: DBConnection) -> None:
        self.conn = connection

    def create_user(self, create_request: CreateUserRequest) -> UserResponse:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                INSERT into users
                VALUES
                ()
"""
            )
