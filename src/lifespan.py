from fastapi import FastAPI
from src.database.sqlite import init_db, get_db_connection
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize the database
    init_db()
    yield
    # Close the database connection
    conn = get_db_connection()
    conn.close()
