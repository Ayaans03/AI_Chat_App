# Added the database connection engine so that it can we imported
from sqlalchemy import create_engine
from app.models.user import Base
from .config import settings
from sqlalchemy.orm import Session
from fastapi import Depends
from typing import Annotated

engine = create_engine(
    settings.postgres_connection_string,
    pool_recycle=3600,
    max_overflow=3,
    pool_pre_ping=True,
    pool_size=4,
)
Base.metadata.create_all(bind=engine)

def get_db():
    with Session(engine) as session:
        yield session

db_session = Annotated[Session, Depends(get_db)]

