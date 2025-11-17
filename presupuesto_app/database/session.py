from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import Column, Integer, String, Text, Numeric, ForeignKey, Table
import os


# Database path
DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "app_database.db")

# Create directory if not exist
if not os.path.exists(DB_DIR):
    os.makedirs(DB_DIR)
    
# URL to connect to SQLite
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

# Create DB engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},  # Necesary for SQLite
    echo=True   # To see queries (optional, delete in production)
)

# Create local session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base for models
class Base(DeclarativeBase):
    pass

def get_db():
    """Get session fron database function

    Yields:
        object: Database object
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def create_tables():
    """Create all database tables 
    """
    Base.metadata.create_all(bind=engine)
    
if __name__ == "__main__":
    print("Creando tablas en la base de datos...")
    
    create_tables()