from prompt.agent import agent_prompt
from repositories import task_repository
from repositories import goal_repository
from datetime import date
from openai import OpenAI
import json

client = OpenAI()

def run_daily_agent(db, user_id):
    # 1. Get active goals with tasks
    active_goals = goal_repository.get_active_goals(db)

    context_value = generate_new_deadline_for_active_tasks(active_goals)

    # 3. Send context to AI
    structured_data = send_context_to_ai(context_value)

    # 4. Make sure output is fully JSON-serializable
    response = make_json_serializable(structured_data)
    
    task_repository.apply_ai_decisions(db, response, user_id)

def generate_new_deadline_for_active_tasks(active_goals):
    goals_by_id = {}
    for row in active_goals:
        goal_id = str(row["id"])  # ensure string
        goal_title = row["title"]

        if goal_id not in goals_by_id:
            goals_by_id[goal_id] = {
                "goal_title": goal_title,
                "tasks": [],
            }

        if row["task_id"] is not None:
            deadline = row["deadline"]
            goals_by_id[goal_id]["tasks"].append({
                "unique_task_id": str(row["task_id"]),
                "title": row["task_title"],
                "deadline": deadline.isoformat() if deadline else None,
                "priority": row["priority"],
                "status": row["status"],
            })

    context_value = {
        "date": date.today().isoformat(),
        "active_goals": list(goals_by_id.values()),
    }
    return context_value


def send_context_to_ai(context):
    prompt = agent_prompt(context)

    # Call the AI
    response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            max_tokens=1200
    )

    ai_content = response.choices[0].message.content

    # Parse JSON
    structured_data = json.loads(ai_content)

    # Ensure unique_task_id exists in all sections
    for section in ["overdue_tasks", "today_focus", "deadline_updates"]:
            for task in structured_data.get(section, []):
                if "unique_task_id" not in task or not task["unique_task_id"]:
                    task["unique_task_id"] = "unknown"

    return structured_data
        
def make_json_serializable(obj):
    """Recursively convert to pure dict/list with primitive types for FastAPI."""
    if isinstance(obj, dict):
        return {k: make_json_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [make_json_serializable(v) for v in obj]
    else:
        return obj