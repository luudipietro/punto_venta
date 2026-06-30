# Importamos la Base y todos los modelos para que queden registrados en Base.metadata
from core.database import Base
from domain.models.brand import Brand
from domain.models.category import Category
from domain.models.product import Product