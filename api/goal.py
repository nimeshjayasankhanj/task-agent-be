from schemas.goal import Goal
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from utils.response import success_response, error_response
from services import goal_service

router = APIRouter(prefix="/goal", tags=["Goals"])

@router.post("/")
def generate_goal_based_un_user_input(data: Goal, db: Session = Depends(get_db)):
    try:
        goal_service.create_user_goal(db, data)
        return success_response(None, 'Goal created successfully', 201)
    except Exception as e:
        return error_response('something went wrong while creating goal', 500, str(e))

@router.get('/get-active-goals-count')
def get_active_goals(db: Session = Depends(get_db)):
    try:
        active_goals = goal_service.get_active_goals_count(db)
        return  success_response(active_goals, 'retrieved active goals', 200)
    except Exception as e:
        return error_response('something went wrong while getting active goals', 500, str(e))
