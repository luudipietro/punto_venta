from pydantic import BaseModel
from typing import Optional
from schemas.category_schema import CategoriaResponse
from schemas.marca_schema import MarcaResponse

class ProductoResponse(BaseModel):
    id: int
    nombre: str
    precio: float
    # Al declarar esto, Pydantic/FastAPI automáticamente traerá los datos de la relación
    categoria: CategoriaResponse 
    marca: MarcaResponse

    class Config:
        from_attributes = True