import json
from benchmark.shemas import TaskResult

def parse_events(output: str) -> list:
    events = []

    for line in output.splitlines():
        try:
            event = json.loads(line)
            events.append(event)
        except json.JSONDecodeError:
            continue
    return events 

def calc_metrics(events: list) -> dict[TaskResult]:
    metrics = {
        "input_tokens": 0,
        "output_tokens": 0,
        "reasoning_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
        "cost": 0.0,
        "steps": 0,
        "tool_calls": 0,
    }
    for event in events:
        event_type = event.get("type")
        if event_type == "step_finish":
            part = event.get("part", {})
            tokens = part.get("tokens", {})
            input_tokens = tokens.get("input", 0)
            output_tokens = tokens.get("output", 0)
            reasoning_tokens = tokens.get("reasoning", 0)
            cache = tokens.get("cache", {})
            cache_read_tokens = cache.get("read", 0)
            cache_write_tokens = cache.get("write", 0)
            cost = part.get("cost", 0.0)
            metrics["cost"] += cost
            metrics["steps"] += 1
            metrics["input_tokens"] += input_tokens
            metrics["output_tokens"] += output_tokens
            metrics["reasoning_tokens"] += reasoning_tokens
            metrics["cache_read_tokens"] += cache_read_tokens   
            metrics["cache_write_tokens"] += cache_write_tokens


        elif event_type == "tool_use":
            metrics["tool_calls"] += 1


    return metrics

if __name__ == "__main__":
    from pathlib import Path

    result = json.loads(
        Path("results/001.json").read_text(encoding="utf-8")
    )

    events = parse_events(result["output"])

    print(len(events))
    print(calc_metrics(events))