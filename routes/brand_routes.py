from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from repositories.brand_repo import SQLAlchemyBrandRepository
from services.brand_service import BrandService
from schemas.brand_schema import BrandCreate, BrandResponse

router = APIRouter(prefix="/marcas", tags=["Brands"])

def get_brand_service(db: Session = Depends(get_db)) -> BrandService:
    repository = SQLAlchemyBrandRepository(db)
    return BrandService(repository)

@router.post("/", response_model=BrandResponse)
def create_brand(
    brand: BrandCreate, 
    service: BrandService = Depends(get_brand_service)
):
    try:
        return service.create_brand(brand)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[BrandResponse])
def get_brands(service: BrandService = Depends(get_brand_service)):
    return service.get_all_brands()

@router.get("/{brand_id}", response_model=BrandResponse)
def get_brand(
    brand_id: int, 
    service: BrandService = Depends(get_brand_service)
):
    try:
        return service.get_brand(brand_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))