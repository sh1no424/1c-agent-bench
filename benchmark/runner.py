import subprocess
import json
import time
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def run_task(task, model, workspace, timeout):
    opencode_path = shutil.which("opencode")
    if opencode_path is None:
        raise RuntimeError("opencode cli not found in PATH")
    start_time = time.perf_counter()
    result = subprocess.run(
        [
            opencode_path,
            "run",
            "--model", model,
            "--agent", "plan",
            "--format", "json",
            task["prompt"]
        ],
        cwd = workspace,
        capture_output=True,
        encoding="utf-8",
        errors = "replace",
        timeout=timeout
    )
    duration = time.perf_counter() - start_time

    return {
        "task_id": task["id"],
        "model": model,
        "duration": round(duration, 2),
        "exit_code": result.returncode,
        "output": result.stdout,
        "errors": result.stderr
    } 

def run_benchmark(model, workspace, timeout):
    
    tasks = json.loads(Path(BASE_DIR / "tasks.json").read_text(encoding="utf-8"))

    results_dir = BASE_DIR / "results"
    results_dir.mkdir(exist_ok=True)

    for task in tasks:
        print(f"Running task {task['id']}...")
        result = run_task(task, model, workspace, timeout)
        path = results_dir / f"{task['id']}.json"
        path.write_text(json.dumps(result, indent=4))
        print(f"finished in {result['duration']} seconds, exit code: {result['exit_code']}, output length: {len(result['output'])}, errors length: {len(result['errors'])}")
