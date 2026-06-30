from sqlalchemy.orm import Session
from typing import List, Optional
from domain.interfaces.category_interface import ICategoryRepository
from domain.models.category import Category

class SQLAlchemyCategoryRepository(ICategoryRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: int) -> Optional[Category]:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_all(self) -> List[Category]:
        return self.db.query(Category).all()

    def create(self, category: Category) -> Category:
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category