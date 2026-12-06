import argparse
from pathlib import Path
from benchmark.runner import run_benchmark


def main():
    parser = argparse.ArgumentParser(description='1c agent benchmark')
    parser.add_argument("--model", required=True, type=str, help="Model name")
    parser.add_argument("--workspace", required=True, type=Path, help="Workspace path")
    parser.add_argument("--timeout", type=int, default=300, help="Timeout in seconds")

    args = parser.parse_args()

    print(args.model)
    print(args.workspace)
    print(args.timeout) 

    run_benchmark(args.model, args.workspace, args.timeout)

if __name__ == "__main__":
    main()