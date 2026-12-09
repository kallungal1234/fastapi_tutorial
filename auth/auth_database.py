
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus
import os 

# MYSQL_USER = "anu"
# MYSQL_PASSWORD = "Anu@2222"
# MYSQL_HOST = "localhost"
# MYSQL_PORT = "3306"
# MYSQL_DATABASE = "fastapi_db"

MYSQL_USER = os.getenv("MYSQL_USER", "anu")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "Anu@2222")
MYSQL_HOST = os.getenv("MYSQL_HOST", "localhost")
MYSQL_PORT = os.getenv("MYSQL_PORT", "3306")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "fastapi_db")

DATABASE_URL = (
    f"mysql+pymysql://{MYSQL_USER}:"
    f"{quote_plus(MYSQL_PASSWORD)}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"
)

# Database connection
engine = create_engine(
    echo=  True,
    pool_pre_ping= True 
 )

# Database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Dependency for database sessions
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Base model
Base = declarative_base()
