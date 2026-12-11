from typing import TypedDict

class EvaluationResult(TypedDict):
    total: int
    correct: int
    score: float
    passed: bool
    failed_fields: list

class TaskResult(TypedDict):
    status: str
    task_id: str
    model: str
    duration: float
    exit_code: int
    output: str
    errors: str
    metrics: dict 
    evaluation: EvaluationResult | None

