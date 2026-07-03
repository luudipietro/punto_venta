from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.database import get_db
from repositories.category_repo import SQLAlchemyCategoryRepository
from services.category_service import CategoryService
from schemas.category_schema import CategoryCreate, CategoryResponse, CategoryUpdate

router = APIRouter(prefix="/categorias", tags=["Categories"])

def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    repository = SQLAlchemyCategoryRepository(db)
    return CategoryService(repository)

@router.post("/", response_model=CategoryResponse)
def create_category(
    category: CategoryCreate, 
    service: CategoryService = Depends(get_category_service)
):
    try:
        return service.create_category(category)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[CategoryResponse])
def get_categories(service: CategoryService = Depends(get_category_service)):
    return service.get_all_categories()

@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int, 
    service: CategoryService = Depends(get_category_service)
):
    try:
        return service.get_category(category_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    

@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    category_data: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
):
    try:
        return service.update_category(category_id, category_data)
    except ValueError as e:
        # Si get_category falla es 404, si otra regla falla podría ser 400.
        # Para simplificar, asumimos 404 si no lo encuentra.
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{category_id}", status_code=204) # 204 significa "No Content" (Éxito sin devolver JSON)
def delete_category(
    category_id: int,
    service: CategoryService = Depends(get_category_service)
):
    try:
        service.delete_category(category_id)
        return None # Al ser 204, no se devuelve cuerpo en la respuesta
    except ValueError as e:
        # Si intentan borrar una categoría con productos, devolvemos un 409 Conflict o 400 Bad Request
        raise HTTPException(status_code=400, detail=str(e))