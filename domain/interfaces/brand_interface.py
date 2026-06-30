from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models.brand     import Brand

class IBrandRepository(ABC):
    @abstractmethod
    def get_by_id(self, brand_id: int) -> Optional[Brand]:
        pass

    @abstractmethod
    def get_all(self) -> List[Brand]:
        pass

    @abstractmethod
    def create(self, brand: Brand) -> Brand:
        pass