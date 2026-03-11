


from model.tasks import Task
from sqlalchemy import select, and_
from model.goal import Goal


def save_user_goal(data,db):
    try:
        goal = Goal(user_id = '5ba8a198-134f-437a-aa42-6e9e0b10bcc3',title = data['goal_title'])
        db.add(goal)
        db.commit()
        db.refresh(goal)
        return goal.id
    except Exception as e:
        return {"error": str(e)}
    
def get_active_goals(db):
    stmt = (
        select(
            Goal.id,
            Goal.title,
            Task.id.label("task_id"),
            Task.title.label("task_title"),
            Task.deadline,
            Task.priority,
            Task.status,
        )
        .join(
            Task,
            and_(
                Goal.id == Task.goal_id,
                Task.status == "pending",
            ),
            isouter=True,
        )
        .where(Goal.status == "active")
        .where(Goal.user_id == "5ba8a198-134f-437a-aa42-6e9e0b10bcc3")
    )

    rows = db.execute(stmt).mappings().all()

    return rows

def get_active_goals_count(db):
    return db.query(Goal).where(Goal.status == 'active').count()