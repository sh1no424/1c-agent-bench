import subprocess
import json
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_DIR = Path() 
MODEL = ""

def run_task(task):
    start_time = time.perf_counter()
    result = subprocess.run(
        [
            "opencode",
            "run",
            "--model", MODEL,
            "--agent", "plan",
            "--format", "json",
            task["prompt"]
        ],
        cwd = WORKSPACE_DIR,
        capture_output=True,
        encoding="utf-8",
        errors = "replace"
    )
    duration = time.perf_counter() - start_time

    return {
        "task_id": task["id"],
        "model": MODEL,
        "duration": round(duration, 2),
        "exit_code": result.returncode,
        "output": result.stdout,
        "errors": result.stderr
    } 

def main():
    tasks = json.loads(Path(BASE_DIR / "tasks.json").read_text())

    results_dir = BASE_DIR / "results"
    results_dir.mkdir(exist_ok=True)

    for task in tasks:
        print(f"Running task {task['id']}...")
        result = run_task(task)
        path = results_dir / f"{task['id']}.json"
        path.write_text(json.dumps(result, indent=4))
        print(f"finished in {result['duration']} seconds, exit code: {result['exit_code']}, output length: {len(result['output'])}, errors length: {len(result['errors'])}")

if __name__ == "__main__":
    main()
    