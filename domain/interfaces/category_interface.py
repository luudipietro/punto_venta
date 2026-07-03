from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models.category import Category

class ICategoryRepository(ABC):
    @abstractmethod
    def get_by_id(self, category_id: int) -> Optional[Category]:
        pass

    @abstractmethod
    def get_all(self) -> List[Category]:
        pass

    @abstractmethod
    def create(self, category: Category) -> Category:
        pass
    @abstractmethod
    def update(self, category: Category, update_data: dict) -> Category:
        pass

    @abstractmethod
    def delete(self, category: Category) -> None:
        pass