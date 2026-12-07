import json
from pathlib import Path
def load_runs() -> list[dict]:
    directory = Path("results")
    runs = []
    for item in directory.iterdir():
        for file in item.glob("*.json"):
            data = json.loads(file.read_text(encoding="utf-8"))
            runs.append(data)
    return runs

if __name__ == "__main__":
    print(load_runs())