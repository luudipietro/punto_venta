from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base

class Product(Base):
    __tablename__ = "producto"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(255), index=True, nullable=False)
    descripcion = Column(String(1000), nullable=True)
    imagen = Column(String(255), nullable=True)
    costo = Column(Float, nullable=False)
    precio = Column(Float, nullable=False)
    
    # Claves Foráneas
    id_categoria = Column(Integer, ForeignKey("categoria.id"), nullable=False)
    id_marca = Column(Integer, ForeignKey("marca.id"), nullable=False)

    # Relaciones directas (Permiten acceder al objeto Marca o Categoria desde el Producto)
    categoria = relationship("Category", back_populates="producto")
    marca = relationship("Brand", back_populates="producto")