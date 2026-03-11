from sqlalchemy.orm import Session
from repositories import user_repository
from schemas.user import Users

# user creation for the given data set
def create_user(db: Session, data: Users) -> None:
    user_repository.create_user(db, data)
    