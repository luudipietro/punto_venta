from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from repositories.product_repo import SQLAlchemyProductRepository
from services.product_service import ProductService
from schemas.product_schema import ProductCreate, ProductResponse

router = APIRouter(prefix="/productos", tags=["Productos"])

# Dependencia para instanciar el servicio con la BD correcta
def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    repository = SQLAlchemyProductRepository(db)
    return ProductService(repository)

@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate, 
    service: ProductService = Depends(get_product_service)
):
    try:
        return service.create_product(product)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[ProductResponse])
def get_products(service: ProductService = Depends(get_product_service)):
    return service.get_all_products()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int, 
    service: ProductService = Depends(get_product_service)
):
    try:
        return service.get_product(product_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))