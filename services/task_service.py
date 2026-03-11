from repositories import task_repository


def get_today_focus_tasks_count(db):
    return  task_repository.get_today_focus_tasks_count(db)

def get_tasks_lists(db):
    return  task_repository.get_tasks_lists(db)