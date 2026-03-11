from sqlalchemy.orm import Session
from prompt.goal import goal_prompt
from repositories import task_repository,goal_repository
# from repositories import goal_repository
from datetime import datetime, timedelta, timezone
from openai import OpenAI
import json

from schemas.goal import Goal

client = OpenAI()


def create_user_goal(db: Session, data: Goal):
    # Generate prompt via given goal
    structured_data = generate_goal_prompt(data.name)

    # save goal
    goal_id =save_goal_data(db, structured_data)
    
    # save tasks
    save_tasks_based_on_goal(db, structured_data, goal_id)

def generate_goal_prompt(goal: str):
    prompt = goal_prompt(goal)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        max_tokens=400
    )
    ai_content = response.choices[0].message.content
    structured_data = json.loads(ai_content)
    return structured_data

def save_goal_data(db: Session, structured_data):
    goal_id = goal_repository.save_user_goal(structured_data, db)
    return goal_id

def save_tasks_based_on_goal(db, structured_data, goal_id):
    tasks = []
    current_deadline = datetime.now(timezone.utc)

    for task in structured_data["tasks"]:
        current_deadline = current_deadline + timedelta(hours=task["estimated_hours"])

        task_obj = {
            "goal_id": goal_id,
            "title": task["title"],
            "description": task["description"],
            "deadline": current_deadline,
            "priority": task["priority"],
            "estimated_hours": task["estimated_hours"],
        }
        tasks.append(task_obj)

    task_repository.save_user_goal_task(tasks, db)

def get_active_goals_count(db: Session):
    return goal_repository.get_active_goals_count(db)