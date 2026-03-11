from starlette.responses import JSONResponse

from services import user_service
from utils.response import error_response, success_response
from schemas.user import Users
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db

router = APIRouter(prefix="/user", tags=["User"])

@router.post("/")
def create_user(data: Users, db: Session = Depends(get_db))-> JSONResponse:
    try:
        user_service.create_user(db,data)
        return success_response(None,'user successfully created',201)
    except Exception as e:
        return error_response('user does not created', 500, str(e))

