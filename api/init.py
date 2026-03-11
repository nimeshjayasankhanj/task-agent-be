from .goal import router as goal_router
from .user import router as user_router
from .tasks import  router as task_router

all_routers = [
    goal_router,
    user_router,
    task_router
]