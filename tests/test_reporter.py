import json
import pytest
from benchmark.reporter import show_results
list_task = [
    {
        "status": "success",
        "task_id": "001-тест",
        "model": "test-model",
        "duration": 52.22, 
        "evaluation": {
            "score": 0
        },
    },
    {
        "status": "success",
        "task_id": "002-тест",
        "model": "test-model",
        "duration": 52.22, 
        "evaluation": None,
    }
]

def test_show_result(capsys):
    show_results(list_task)
    output = capsys.readouterr().out
    row = next(line for line in output.splitlines() if "001-тест" in line)
    score_cell = row.split("│")[-2].strip()
    assert score_cell == "0"
    row = next(line for line in output.splitlines() if "002-тест" in line)
    score_cell = row.split("│")[-2].strip()
    assert score_cell == "---" 