from fastapi import APIRouter

from .dependencies import GarmentRepo
from .models import CreateGarmentRequest, GarmentResponse

router = APIRouter()


@router.post("/create-garment")
def create_user(
    create_request: CreateGarmentRequest, garment_repository: GarmentRepo
) -> GarmentResponse:
    created_garment = garment_repository.create_garment(
        garment_create_request=create_request
    )
    return created_garment


@router.get("/get-garments")
def get_garments(garment_repository: GarmentRepo) -> list[GarmentResponse]:
    return garment_repository.get_garments()


@router.get("/get-garment/{id}")
def get_garment(garment_repository: GarmentRepo, id: str) -> GarmentResponse | None:
    return garment_repository.get_garment(garment_id=id)


@router.post("/delete-garment/{id}")
def delete_garment(garment_repository: GarmentRepo, id: str) -> None:
    return garment_repository.delete_garment(garment_id=id)
