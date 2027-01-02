from fastapi import APIRouter
from app.services.llm_service import chat_and_update_in_db
from fastapi import HTTPException, Depends
from app.schemas.chat import Chat
from app.schemas.database import MessageResponse
from app.services.llm_service import get_chat_history_from_message_table
from app.core.database import db_session
from app.core.redis import rate_limiting
from app.core.security import get_current_user

router = APIRouter(
    prefix = "/chat",
    tags = ["chat"]
)

@router.post("/chat_with_ai")
def chat_with_ai(data: Chat, session: db_session, user: tuple = Depends(rate_limiting)):
    try:
        _, user_id = user
        request = chat_and_update_in_db(data.text, data.conversation_id, session, user_id)
        return request
    except HTTPException as e:
        raise e

@router.get('/get_chat_history/{conversation_id}', response_model=list[MessageResponse])
def chat_history(conversation_id: int, session: db_session, user: tuple = Depends(get_current_user)):
    try:
        _, user_id = user
        history = get_chat_history_from_message_table(conversation_id, session, user_id)
        return history
    except HTTPException as e:
        raise e