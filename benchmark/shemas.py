from typing import TypedDict

class TaskResult(TypedDict):
    status: str
    task_id: str
    model: str
    duration: float
    exit_code: int
    output: str
    errors: str
    metrics: dict 