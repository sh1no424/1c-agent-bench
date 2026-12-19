import subprocess
import json
import time
import shutil
from datetime import datetime
from pathlib import Path
from benchmark.metrics import parse_events, calc_metrics
from benchmark.evaluator import parse_answer, evaluate_answer

BASE_DIR = Path(__file__).resolve().parent.parent


def run_task(task, model, workspace, timeout):
    opencode_path = shutil.which("opencode")
    if opencode_path is None:
        raise RuntimeError("opencode cli not found in PATH")
    start_time = time.perf_counter()
    try:
        result = subprocess.run(
            [
                opencode_path,
                "run",
                "--model", model,
                "--agent", "plan",
                "--format", "json",
                task["promt"]
            ],
            cwd = workspace,
            capture_output=True,
            encoding="utf-8",
            errors = "replace",
            timeout=timeout
        )
    except subprocess.TimeoutExpired as e:
        output = e.stdout or ""
        errors = e.stderr or ""

        if isinstance(output, bytes):
            output = output.decode("utf-8", errors="replace")

        if isinstance(errors, bytes):
            errors = errors.decode("utf-8", errors="replace")

        return {
            "status": "timeout",
            "task_id": task["id"],
            "evaluation_type": task["evaluation_type"],
            "model": model,
            "duration": round(time.perf_counter() - start_time, 2),
            "exit_code": None,
            "output": output,
            "errors": errors or f"Task timed out after {timeout} seconds",
            "metrics": calc_metrics(parse_events(output)),
            "evaluation": None
        }
    output = result.stdout
    errors = result.stderr
    duration = time.perf_counter() - start_time
    events = parse_events(output)
    answer = parse_answer(events)
    evaluation_result = None
    if "expected" in task and result.returncode == 0:
        evaluation_result = evaluate_answer(answer, task["expected"],  task["evaluation_type"])
    metrics = calc_metrics(events)
    return {
        "status": "success" if result.returncode == 0 else "failure",
        "task_id": task["id"],
        "evaluation_type": task["evaluation_type"],
        "model": model,
        "duration": round(duration, 2),
        "exit_code": result.returncode,
        "output": output,
        "errors": errors,
        "metrics": metrics,
        "evaluation": evaluation_result
    } 

def run_benchmark(model, workspace, timeout):
    run_id = datetime.now().strftime("%Y-%m-%d_%H-%M-%S_%f")
    tasks = json.loads(Path(BASE_DIR / "tasks.json").read_text(encoding="utf-8"))

    results_dir = BASE_DIR / "results" / run_id
    results_dir.mkdir(parents=True, exist_ok=False)
    for task in tasks:
        print(f"Running task {task['id']}...")
        result = run_task(task, model, workspace, timeout)
        path = results_dir / f"{task['id']}.json"
        path.write_text(json.dumps(result, indent=4, ensure_ascii=False), encoding="utf-8")
        print(f"finished in {result['duration']} seconds, exit code: {result['exit_code']}, output length: {len(result['output'])}, errors length: {len(result['errors'])}")
