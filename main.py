from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apscheduler.schedulers.background import BackgroundScheduler
import os

from api.init import all_routers
from schedule import task_manipulator

app = FastAPI()
scheduler = BackgroundScheduler()

# CORS setup
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Run every day at 6 AM
scheduler.add_job(task_manipulator.daily_ai_job, "cron", hour=6, minute=0)

scheduler.start()

for router in all_routers:
    app.include_router(router)

