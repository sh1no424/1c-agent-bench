import json
from benchmark.schemas import EvaluationResult
from pathlib import Path

def extract_answer(events: list) -> str:
    for event in reversed(events):
        if event.get("type") == "text":
            return event.get("part", {}).get("text", "")
    return "" 

def parse_answer(events: list[dict]) -> dict | None:
    answer = extract_answer(events).strip().removeprefix("```json").removesuffix("```").strip()
    try:
        parsed = json.loads(answer)
        if isinstance(parsed, dict):
            return parsed
        return None
    except json.JSONDecodeError:
        return None

def evaluate_answer(parsed: dict | None, expected: dict, eval_type: str) -> EvaluationResult:
    
    if eval_type == "json":
       return evaluate_json(parsed, expected)

def evaluate_json(parsed, expected):
    total = 0
    invalid_format = parsed is None
    if parsed == None: 
        parsed = {}
    correct = 0
    failed_fields = []
    for item in expected.items():
        total += 1 
        if item in parsed.items():
            correct += 1
    
        else: 
            failed_fields.append(item[0])
    
    passed = correct == total and total > 0
    if not expected:
        status = "not_evaluated"
    elif invalid_format:
        status = "invalid_format"
    elif passed:
        status = "passed"
    else:
        status = "incorrect_answer"
    
    score = correct / total if total > 0 else 0.0
    evaluation_result = {
        "total": total,
        "correct": correct,
        "score": score,
        "status": status,
        "passed": passed,
        "failed_fields": failed_fields
        }
    return evaluation_result
