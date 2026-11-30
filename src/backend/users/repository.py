from secrets import token_urlsafe

from psycopg import Connection
from psycopg.rows import TupleRow

from users.models import CreateUserRequest, UserResponse


class UserRepository:
    def __init__(self, connection: Connection[TupleRow]) -> None:
        self.conn = connection

    def create_user(self, create_request: CreateUserRequest) -> UserResponse:
        user = UserResponse(
            id=token_urlsafe(7),
            name=create_request.name,
            avatar_id=create_request.avatar_id,
        )
        with self.conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO users (id, name, avatar_id)
                VALUES (%s, %s, %s)
                """,
                (user.id, user.name, user.avatar_id),
            )
        return user

    def get_users(self) -> list[UserResponse]:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM users
                """
            )
            result = cur.fetchall()

        return [
            UserResponse(id=row[0], name=row[1], avatar_id=row[2]) for row in result
        ]

    def get_user(self, user_id: str) -> UserResponse | None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM users
                WHERE id = %s
                """,
                (user_id,),
            )
            result = cur.fetchone()
            if result is None:
                return None
        return UserResponse(id=result[0], name=result[1], avatar_id=result[2])

    def delete_user(self, user_id: str) -> None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                DELETE
                FROM users
                WHERE id = %s
                """,
                (user_id,),
            )
