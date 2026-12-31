from fastapi import APIRouter
from app.services.database_service import check_postgres_connection
from app.core.database import db_session
from fastapi import HTTPException

router = APIRouter(
    prefix= "/database",
    tags= ["database"]
)

@router.get('/check_postgre_db')
def postgre_db(session: db_session):
    try:
        status = check_postgres_connection(session)
        return status
    except HTTPException as e:
        raise e