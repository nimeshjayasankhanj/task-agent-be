from sqlalchemy.orm import Session
from model.user import User
from schemas.user import Users

def create_user(db: Session, data: Users) -> None:
    user = User(name=data.name, email=data.email)
    db.add(user)
    db.commit()
    db.refresh(user)