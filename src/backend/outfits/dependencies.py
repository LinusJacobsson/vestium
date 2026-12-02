from typing import Annotated

from core.dependencies import DBConnection
from fastapi import Depends

from outfits.repository import OutfitRepository


def get_outfit_repository(
    conn: DBConnection,
) -> OutfitRepository:
    return OutfitRepository(conn)


OutfitRepo = Annotated[
    OutfitRepository,
    Depends(get_outfit_repository),
]
