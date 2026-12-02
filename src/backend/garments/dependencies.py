from typing import Annotated

from core.dependencies import DBConnection
from fastapi import Depends

from garments.repository import GarmentRepository


def get_user_repository(
    conn: DBConnection,
) -> GarmentRepository:
    return GarmentRepository(conn)


GarmentRepo = Annotated[
    GarmentRepository,
    Depends(get_user_repository),
]
