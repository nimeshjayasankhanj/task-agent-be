import json

def agent_prompt(context):
    prompt = f"""
        You are an autonomous productivity optimization agent.

        Today is: {context['date']}

        Below is the user's current productivity state in JSON:

        {json.dumps(context, indent=2)}

        Your job:

        1. Identify overdue tasks.
        2. Select up to 3 highest-impact tasks for today.
        3. Suggest new realistic deadlines if current ones are unrealistic.
        4. Briefly explain why those tasks were selected.

        IMPORTANT:
        - Include the **unique_task_id** for every task.
        - Return strictly valid JSON.
        - Do not include any text outside JSON.

        Return JSON in this exact format:

        {{
        "overdue_tasks": [
            {{
            "unique_task_id": "string",
            "title": "string",
            "reason": "string"
            }}
        ],
        "today_focus": [
            {{
            "unique_task_id": "string",
            "title": "string",
            "reason": "string"
            }}
        ],
        "deadline_updates": [
            {{
            "unique_task_id": "string",
            "title": "string",
            "suggested_deadline": "YYYY-MM-DD",
            "reason": "string"
            }}
        ]
        }}
        """
    return prompt