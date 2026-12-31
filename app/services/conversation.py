from sqlalchemy.orm import Session
from app.models.conversation import Conversation
from sqlalchemy import select
from fastapi import HTTPException

def get_conversation_id(user_id, session: Session):
    try:
        conversation_id = Conversation(
            user_id = user_id
        )
        session.add(conversation_id)
        session.commit()
        session.refresh(conversation_id)
        return conversation_id
    except HTTPException as e:
        raise e

def get_all_conversation(user_id, session: Session):
    try:
        result = session.execute(select(Conversation).where(Conversation.user_id==user_id)).scalars().all()
        return result
    except HTTPException as e:
        raise e