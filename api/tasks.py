from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from services import task_service
from utils.response import error_response, success_response

router = APIRouter(prefix="/task", tags=["Tasks"])

@router.get('/today-focus-tasks-count')
def get_today_focus_tasks_count(db: Session = Depends(get_db)):
    try:
        data = task_service.get_today_focus_tasks_count(db)
        return  success_response(data,'successfully retrieved today focus tasks count')
    except Exception as e:
        return  error_response('Something went wrong while getting today focus tasks count', 500, str(e))

@router.get('/lists')
def get_tasks_lists(db: Session = Depends(get_db)):
    try:
        data = task_service.get_tasks_lists(db)
        return  success_response(data,'successfully retrieved lists',200)
    except Exception as e:
        return  error_response('Something went wrong while retrieving lists', 500, str(e))