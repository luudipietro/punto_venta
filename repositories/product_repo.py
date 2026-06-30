from sqlalchemy.orm import Session
from typing import List, Optional
from domain.interfaces import IProductRepository
from domain.models import Product

class SQLAlchemyProductRepository(IProductRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self.db.query(Product).filter(Product.id == product_id).first()

    def get_all(self) -> List[Product]:
        return self.db.query(Product).all()

    def create(self, producto: Product) -> Product:
        self.db.add(producto)
        self.db.commit()
        self.db.refresh(producto)
        return producto