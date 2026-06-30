from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models import Product

class IProductRepository(ABC):
    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        pass

    @abstractmethod
    def get_all(self) -> List[Product]:
        pass

    @abstractmethod
    def create(self, producto: Product) -> Product:
        pass