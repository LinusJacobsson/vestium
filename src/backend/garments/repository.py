from secrets import token_urlsafe

from psycopg import Connection
from psycopg.rows import TupleRow

from garments.models import CreateGarmentRequest, GarmentResponse


class GarmentRepository:
    def __init__(self, connection: Connection[TupleRow]) -> None:
        self.conn = connection

    def create_garment(
        self, garment_create_request: CreateGarmentRequest
    ) -> GarmentResponse:
        garment = GarmentResponse(
            garment_id=token_urlsafe(7),
            owner_id=garment_create_request.owner_id,
            category=garment_create_request.category,
            color=garment_create_request.color,
            brand=garment_create_request.brand,
            size=garment_create_request.size,
            status=garment_create_request.status,
        )
        with self.conn.cursor() as cur:
            cur.execute(
                """
                INSERT
                INTO garments
                (id, owner_id, category, color, brand, size, status, created_by, created_at, updated_at)
                """,
                (
                    garment.garment_id,
                    garment.owner_id,
                    garment.category,
                    garment.color,
                    garment.brand,
                    garment.size,
                    garment.status,
                ),
            )
        return garment

    def get_garment(self, garment_id: str) -> GarmentResponse | None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM garments
                WHERE garment_id = %s
                """,
                (garment_id,),
            )
            garment = cur.fetchone()
            if garment is None:
                return None
        return GarmentResponse(
            garment_id=garment[0],
            owner_id=garment[1],
            category=garment[2],
            color=garment[3],
            brand=garment[4],
            size=garment[5],
            status=garment[6],
        )

    def update_garment(
        self, garment_id: str, garment_update_request: CreateGarmentRequest
    ) -> GarmentResponse | None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                UPDATE garments
                SET owner_id = %s, category = %s, color = %s, brand = %s, size = %s, status = %s
                WHERE id = %s
                """,
                (
                    garment_update_request.owner_id,
                    garment_update_request.category,
                    garment_update_request.color,
                    garment_update_request.brand,
                    garment_update_request.size,
                    garment_update_request.status,
                    garment_id,
                ),
            )
        return self.get_garment(garment_id)

    def get_garments(self) -> list[GarmentResponse]:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT *
                FROM garments
                """
            )
            result = cur.fetchall()

        return [
            GarmentResponse(
                garment_id=row[0],
                owner_id=row[1],
                category=row[2],
                color=row[3],
                brand=row[4],
                size=row[5],
                status=row[6],
            )
            for row in result
        ]

    def delete_garment(self, garment_id: str) -> None:
        with self.conn.cursor() as cur:
            cur.execute(
                """
                DELETE
                FROM garments
                WHERE id = %s
                """,
                (garment_id,),
            )
