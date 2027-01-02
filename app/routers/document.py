from fastapi import APIRouter, Depends
from app.services.document_service import chunk_embedding_insert
from fastapi import HTTPException
from app.schemas.document import Document
from app.core.database import db_session
from app.core.security import get_current_user

router = APIRouter(
    prefix="",
    tags= ["document"]
)

@router.post("/document")
def chunk_embbed_store(data: Document, session: db_session, user: tuple = Depends(get_current_user)):
    try:
        _, user_id = user
        chunk_embedding_insert(data.text, session, user_id)
        return {"Message": "Chunking, embedding, and insertion to DB completed."}
    except HTTPException as e:
        raise e