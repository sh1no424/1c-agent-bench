import json
from pathlib import Path
directory = Path("results")
def load_runs(results_dir: Path) -> list[dict]:
    runs = []
    for item in directory.iterdir():
        for file in item.glob("*.json"):
            data = json.loads(file.read_text(encoding="utf-8"))
            print(data)
    return runs

if __name__ == "__main__":
    print(load_runs(directory))