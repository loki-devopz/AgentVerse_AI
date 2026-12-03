import time
from datetime import datetime, timezone
from ..config import settings

def make_plan(goal: str):
    clean = goal.strip().rstrip(".")
    return [
        {"step": 1, "title": "Understand the goal", "detail": f"Identify the requested outcome: {clean[:180]}", "status": "completed"},
        {"step": 2, "title": "Break down the task", "detail": "Separate the request into research, analysis, and response activities.", "status": "completed"},
        {"step": 3, "title": "Select capabilities", "detail": "Use only registered tools when a tool is required.", "status": "completed"},
        {"step": 4, "title": "Prepare the result", "detail": "Summarize the result and state any limitations.", "status": "completed"},
    ]

def run_agent(goal: str, system_prompt: str = ""):
    started = time.perf_counter()
    plan = make_plan(goal)
    mode = "demo"
    answer = (
        "Demo agent completed the request.\n\n"
        f"Goal: {goal}\n\n"
        "Execution summary: I identified the goal, created a four-step high-level plan, "
        "checked the available registered capabilities, and prepared this response. "
        "Configure OPENAI_API_KEY in backend/.env to enable live LLM responses."
    )
    if settings.openai_api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=settings.openai_api_key)
            response = client.chat.completions.create(
                model=settings.openai_model,
                messages=[
                    {"role":"system","content": system_prompt or "You are a helpful AI agent. Give concise execution summaries; do not reveal private reasoning."},
                    {"role":"user","content": f"Complete this task. Provide the result and a concise summary of actions, not hidden chain-of-thought:\n{goal}"}
                ],
                temperature=0.2,
            )
            answer = response.choices[0].message.content or "The model returned an empty response."
            mode = "openai"
        except Exception as exc:
            answer += f"\n\nLLM fallback: {type(exc).__name__}: {str(exc)[:240]}"
    return {"answer": answer, "plan": plan, "mode": mode,
            "duration_seconds": round(time.perf_counter()-started, 4),
            "completed_at": datetime.now(timezone.utc)}
