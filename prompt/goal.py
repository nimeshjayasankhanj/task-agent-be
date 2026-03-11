def goal_prompt(name: str):
    prompt = f"""
        You are a productivity planning assistant.

        Break the following goal into small actionable tasks.

        Goal: "{name}"

        Return the response strictly in valid JSON format.
        Do not return any explanation or text outside JSON.

        Use this exact structure:

        {{
        "goal_title": "string",
        "tasks": [
            {{
            "title": "string",
            "description": "string",
            "priority": "low | medium | high",
            "estimated_hours": number
            }}
        ]
        }}

        Rules:
        - Minimum 5 tasks
        - Tasks must be practical and specific
        - estimated_hours must be a number
        - priority must be one of: low, medium, high
        """
    return prompt