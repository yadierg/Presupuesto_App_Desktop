import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.Manager import DatabaseManager
from database.session import create_tables

if __name__ == "__main__":
    print("creando tablas...")
    create_tables()
    
    