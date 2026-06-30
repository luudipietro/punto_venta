from typing import List
from domain.interfaces.brand_interface import IBrandRepository
from domain.models.brand import Brand
from schemas.brand_schema import BrandCreate

class BrandService:
    def __init__(self, repository: IBrandRepository):
        self.repository = repository
    
    def get_brand(self, brand_id: int) -> Brand:
        brand = self.repository.get_by_id(brand_id)
        if not brand:
            raise ValueError('Marca no encontrada')
        return brand
    def get_al_brands(self)-> List[Brand]:
        return self.repository.get_all()
    
    def create_brand(self, brand_data: Brand)-> Brand:
        new_brand = Brand(**brand_data.model_dump())
        return self.repository.create(new_brand)
        
        
        