from secrets import token_urlsafe

from psycopg import Connection
from psycopg.rows import TupleRow

from outfits.models import CreateOutfitRequest, OutfitResponse


class OutfitRepository:
    def __init__(self, connection: Connection[TupleRow]) -> None:
        self.conn = connection

    def create_outfit(
        self, outfit_create_request: CreateOutfitRequest
    ) -> OutfitResponse:
        outfit = OutfitResponse(
            outfit_id=token_urlsafe(7),
            owner_id=outfit_create_request.owner_id,
            name=outfit_create_request.name,
            garments=outfit_create_request.garments,
        )
        with self.conn.cursor() as cur:
            cur.execute(
                """
                INSERT
                INTO outfits
                (id, owner_id, category, color, brand, size, status, created_by, created_at, updated_at)
                """,
                (
                    outfit.outfit_id,
                    outfit.owner_id,
                    outfit.name,
                    outfit.garments,
                ),
            )
        return outfit

    def get_outfit(self, outfit_id: str) -> OutfitResponse | None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM outfits
                WHERE outfit_id = %s
                """,
                (outfit_id,),
            )
            outfit = cur.fetchone()
            if outfit is None:
                return None
        return OutfitResponse(
            outfit_id=outfit[0],
            owner_id=outfit[1],
            name=outfit[2],
            garments=outfit[3],
        )

    def update_outfit(
        self, outfit_id: str, outfit_update_request: CreateOutfitRequest
    ) -> OutfitResponse | None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                UPDATE outfits
                SET owner_id = %s, category = %s, color = %s, brand = %s, size = %s, status = %s
                WHERE id = %s
                """,
                (
                    outfit_update_request.owner_id,
                    outfit_update_request.name,
                    outfit_update_request.garments,
                    outfit_id,
                ),
            )
        return self.get_outfit(outfit_id)

    def delete_outfit(self, outfit_id: str) -> None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                DELETE
                FROM outfits
                WHERE id = %s
                """,
                (outfit_id,),
            )

    def get_outfits(self) -> list[OutfitResponse]:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM outfits
                """
            )
            result = cur.fetchall()

        return [
            OutfitResponse(
                outfit_id=row[0],
                owner_id=row[1],
                name=row[2],
                garments=row[3],
            )
            for row in result
        ]
