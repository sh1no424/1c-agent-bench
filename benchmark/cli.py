import argparse
from pathlib import Path
from benchmark.runner import run_benchmark
from benchmark.storage import load_runs
from benchmark.reporter import show_results

def main():
    parser = argparse.ArgumentParser(description='1c agent benchmark')
    subparser = parser.add_subparsers(
        dest = "command",
        required=True
    )
    run_parser = subparser.add_parser("run")
    result_parser = subparser.add_parser("results")
    run_parser.add_argument("--model", required=True, type=str, help="Model name")
    run_parser.add_argument("--workspace", required=True, type=Path, help="Workspace path")
    run_parser.add_argument("--timeout", type=int, default=300, help="Timeout in seconds")
    args = parser.parse_args()
    if args.command == "run":
        run_benchmark(args.model, args.workspace, args.timeout)
    elif args.command == "results":
        show_results(load_runs())

if __name__ == "__main__":
    main()