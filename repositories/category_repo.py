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
        return 
    
    def update(self, category: Category, update_data: dict) -> Category:
        # Actualizamos solo los campos que vienen en el diccionario
        for key, value in update_data.items():
            setattr(category, key, value)
        
        self.db.commit()
        self.db.refresh(category)
        return category

    def delete(self, category: Category) -> None:
        self.db.delete(category)
        self.db.commit()