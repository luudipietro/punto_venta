from typing import List
from domain.interfaces.category_interface import ICategoryRepository
from domain.models.category import Category
from schemas.category_schema import CategoryCreate

class CategoryService:
    def __init__(self, repository: ICategoryRepository):
        self.repository = repository

    def get_category(self, category_id: int) -> Category:
        category = self.repository.get_by_id(category_id)
        if not category:
            raise ValueError("Categoría no encontrada")
        return category

    def get_all_categories(self) -> List[Category]:
        return self.repository.get_all()

    def create_category(self, category_data: CategoryCreate) -> Category:
        new_category = Category(**category_data.model_dump())
        return self.repository.create(new_category)