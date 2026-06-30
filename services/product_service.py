from typing import List
from domain.interfaces import IProductRepository
from domain.models import Producto
from schemas.product_schema import ProductCreate

class ProductService:
    def __init__(self, repository: IProductRepository):
        self.repository = repository

    def get_product(self, product_id: int) -> Producto:
        producto = self.repository.get_by_id(product_id)
        if not producto:
            raise ValueError("Producto no encontrado") # Puedes crear excepciones personalizadas luego
        return producto

    def get_all_products(self) -> List[Producto]:
        return self.repository.get_all()

    def create_product(self, product_data: ProductCreate) -> Producto:
        # Aquí irían validaciones de negocio (ej. el margen de ganancia, etc.)
        if product_data.precio < product_data.costo:
            raise ValueError("El precio no puede ser menor al costo")
            
        nuevo_producto = Producto(**product_data.model_dump())
        return self.repository.create(nuevo_producto)