from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base

class Category(Base):
    __tablename__ = "categoria"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), index=True, nullable=False)
    descripcion = Column(String(1000), nullable=True)

    # Relación inversa (Una categoría tiene muchos productos)
    productos = relationship("Product", back_populates="category")