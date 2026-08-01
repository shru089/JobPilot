# app/db/database.py

# 1. Import required modules

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase 
from dotenv import load_dotenv
import os 

# 2. Read the DATABASE_URL from the .env file

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the .env file.")

# 3. Create the SQLAlchemy Engine
engine = create_engine(
    DATABASE_URL,
    echo=False,
)
# 4. Create a Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)
# 5. Create a Base class for all models
class Base(DeclarativeBase):
    pass
