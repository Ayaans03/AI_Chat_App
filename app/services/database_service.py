from sqlalchemy import select
from fastapi import HTTPException
from sqlalchemy.orm import Session

# Function to check the database connection by running simple query
def check_postgres_connection(session: Session):
    try:
        session.execute(select(1)).all()
        return {"Message": "Connected to databases"}
    except HTTPException as e:
        raise e