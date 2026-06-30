from pydantic import BaseModel
from typing import Optional

class BrandBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class BrandCreate(BrandBase):
    pass

class BrandResponse(BrandBase):
    id: int

    class Config:
        from_attributes = True