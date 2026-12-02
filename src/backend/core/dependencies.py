from collections.abc import Iterator
from typing import Annotated

from fastapi import Depends, Request
from psycopg import Connection
from psycopg.rows import TupleRow

from core.database import Database


def get_database(request: Request) -> Database:
    db: Database = request.app.state.db
    return db


def get_connection(
    db: Annotated[Database, Depends(get_database)],
) -> Iterator[Connection[TupleRow]]:
    with db.connection() as conn:
        yield conn


DBConnection = Annotated[
    Connection[TupleRow],
    Depends(get_connection, scope="function"),
]
