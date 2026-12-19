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
    result_parser.add_argument("--run-id", required=False, type=str, help = "run_id")
    args = parser.parse_args()
    if args.command == "run":
        run_benchmark(args.model, args.workspace, args.timeout)
    elif args.command == "results":
        runs = load_runs()
        if args.run_id is not None:
            filter_run = []
            for run in runs: 
                if run["run_id"] == args.run_id:
                    filter_run.append(run)
            runs = filter_run
        show_results(runs)
if __name__ == "__main__":
    main()