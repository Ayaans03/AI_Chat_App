from app.core.config import settings
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.core.database import engine
from app.models.user import User
from app.core.security import hash_password
from app.models.conversation import Conversation

def seed_admin():
    email = settings.admin_email
    password = settings.admin_password

    if not email and not password:
        return

    with Session(engine) as session:
        existing = session.execute(select(User).where(User.email == email)).scalar_one_or_none()

        if existing is not None:
            return

        admin = User(email=email,
                     hased_password=hash_password(password.get_secret_value()),
                     role="admin")

        session.add(admin)
        session.commit()

if __name__ == "__main__":
    seed_admin()