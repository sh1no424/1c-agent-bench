import json
from benchmark.schemas import EvaluationResult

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

def evaluate_answer(parsed: dict | None, expected: dict) -> EvaluationResult:
    total = 0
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
    score = correct / total if total > 0 else 0.0
    evaluation_result = {
        "total": total,
        "correct": correct,
        "score": score,
        "passed": passed,
        "failed_fields": failed_fields
    }
    return evaluation_result

if __name__ == "__main__":
    import json
    from pathlib import Path
    from benchmark.metrics import parse_events

    data = json.loads(
        Path(r"C:\Users\Ryzen5\Desktop\1c-agent-harness\results\2026-12-08_17-37-32_392045\002.json").read_text(
            encoding="utf-8"
        )
    )

    events = parse_events(data["output"])
    answer = parse_answer(events)
    print(answer)

