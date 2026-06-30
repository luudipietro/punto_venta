from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Para SQLite: "sqlite:///./tienda.db"
# Para PostgreSQL: "postgresql://user:password@localhost/dbname"
# Para MySQL: "mysql+pymysql://user:password@localhost/dbname"
DATABASE_URL = "sqlite:///./tienda.db" 

# connect_args es necesario solo para SQLite
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()