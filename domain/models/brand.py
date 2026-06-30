from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base

class Brand(Base):
    __tablename__ = "marca"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), index=True, nullable=False)
    descripcion = Column(String(1000), nullable=True)

    # Relación inversa (Una marca tiene muchos productos)
    productos = relationship("Product", back_populates="brand")