from unittest.mock import Mock, patch
from benchmark.runner import run_task
import json
import pytest
@pytest.mark.parametrize(
    "stdout, returncode, strderr, task, test_result",
    [
        (
            {
                "type": "text",
                "part": {
                    "text": '{"documents": 6}'
                }
            },
            0,
            "",
            {
                "id": "test-001",
                "evaluation_type": "json", 
                "promt": "Определи колличество документов",
                "expected": {"documents": 6}
            },
            {'status': 'success', 'task_id': 'test-001',"evaluation_type": "json", 'model': 'test_model', 'duration': 0.0, 'exit_code': 0, 'output': '{"type": "text", "part": {"text": "{\\"documents\\": 6}"}}', 'errors': '', 'metrics': {'input_tokens': 0, 'output_tokens': 0, 'reasoning_tokens': 0, 'cache_read_tokens': 0, 'cache_write_tokens': 0, 'cost': 0.0, 'steps': 0, 'tool_calls': 0}, 'evaluation': {'total': 1, 'correct': 1, 'score': 1.0, 'status': 'passed', 'passed': True, 'failed_fields': []}}
        )
    ]
)

def test_run_task_success(stdout, returncode, strderr, task, test_result):
    fake_result = Mock()
    fake_result.returncode = returncode
    fake_result.stdout = json.dumps(stdout)
    fake_result.stderr = strderr
    with patch("benchmark.runner.shutil.which", return_value = "fake-opencode"):
        with patch("benchmark.runner.subprocess.run") as mock_run:
            mock_run.return_value = fake_result
            result = run_task(
                task = task,
                model="test_model",
                workspace=".",
                timeout=30
            )
        assert result == test_result
