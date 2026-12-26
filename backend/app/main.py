
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine

app = FastAPI(
    title="Medi_Report API",
    description="Backend API for the Medi_Report health platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Medi_report API",
        "status": "running"
    }


@app.get("/health/db")
def check_database():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            result.scalar()

        return {
            "database": "connected",
            "status": "healthy"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
