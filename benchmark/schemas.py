from typing import TypedDict, Literal

class EvaluationResult(TypedDict):
    total: int
    correct: int
    score: float
    status: str
    passed: bool
    failed_fields: list

class TaskResult(TypedDict):
    status: str
    task_id: str
    evaluation_type: str
    model: str
    duration: float
    exit_code: int | None
    output: str
    errors: str
    metrics: dict 
    evaluation: EvaluationResult | None

