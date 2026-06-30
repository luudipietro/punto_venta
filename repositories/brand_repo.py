from sqlalchemy.orm import Session
from typing import List, Optional
from domain.interfaces.brand_interface import IBrandRepository
from domain.models.brand import Brand

class SQLAlchemyBrandRepository(IBrandRepository):
    def __init__(self, db: Session):
        self.db = db
        
    def get_by_id(self, brand_id) -> Optional[Brand]:
        return self.db.query(Brand).filter(Brand.id == brand_id).first()
    
    def get_all(self) -> List[Brand]:
        return self.db.query(Brand).all()
    
    def create(self, brand:Brand) -> Brand:
        self.db.add(brand)
        self.db.commit()
        self.db.refresh(brand)
        return brand