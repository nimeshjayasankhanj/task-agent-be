from sqlalchemy import select
from model.tasks import Task
from datetime import datetime

def save_user_goal_task(data, db):
    try:
        db.bulk_insert_mappings(Task, data)  # no Python for-loop creating Task(...)
        db.commit()
    except Exception as e:
        return {'error': str(e)}
    
def get_pending_tasks(db, goal_ids):
    pending_tasks = select(Task.id,Task.title,Task.description).where(Task.status == "pending").where(Task.goal_id.in_(goal_ids))
    return db.execute(pending_tasks).mappings().all()


def apply_ai_decisions(db, ai_response, user_id):
    """
    Updates task deadlines and marks today's focus tasks based on AI response.
    """
    # 1️⃣ Reset all today_focus to False first
    tasks = db.query(Task).all()
    for task in tasks:
        task.today_focus = False
        db.add(task)
    
    # 2️⃣ Update today's focus tasks
    today_focus_ids = [t["unique_task_id"] for t in ai_response.get("today_focus", [])]
    for id in today_focus_ids:
        task = db.query(Task).filter(Task.id == id).first()
        if task:
            task.today_focus = True
            db.add(task)

    # 3️⃣ Update deadlines
    for update in ai_response.get("deadline_updates", []):
        task = db.query(Task).filter(Task.id == update["unique_task_id"]).first()
        if task:
            task.deadline = datetime.fromisoformat(update["suggested_deadline"]).date()
            db.add(task)

    db.commit()


def get_today_focus_tasks_count(db):
    return db.query(Task).where(Task.today_focus == True).count()

def get_tasks_lists(db):
    tasks =  select(Task.title, Task.description, Task.today_focus,Task.status)
    return db.execute(tasks).scalars().all()