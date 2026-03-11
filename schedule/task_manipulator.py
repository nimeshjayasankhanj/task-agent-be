from sqlalchemy.orm import Session
from db.database import get_db
from fastapi import Depends
from model.user import User
from services import agent_service


def daily_ai_job():
    db: Session = next(get_db())   # ✅ get actual session

    print("Running daily AI optimization job...")

    try:
        # 1️⃣ Fetch all users (or active users)
        users = db.query(User).all()

        for user in users:
            agent_service.run_daily_agent(db, user.id)

        print("Daily AI job completed successfully.")

    except Exception as e:
        print("Error in daily AI job:", e)

    # finally:
        # db.close()