import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine

# Load environment variables from backend/.env
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing from the .env file")

# Create the database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)
