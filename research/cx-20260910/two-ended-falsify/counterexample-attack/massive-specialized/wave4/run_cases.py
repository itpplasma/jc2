"""Run unfinished constrained slices concurrently with separate hard budgets."""
import argparse
import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def run(case, output, seconds):
    command = [sys.executable, str(HERE / "constrained.py"), str(case),
               "--output", str(output), "--seconds", str(seconds)]
    result = subprocess.run(command, capture_output=True, text=True,
                            timeout=seconds + 15)
    return {"case": case.name, "returncode": result.returncode,
            "stdout": result.stdout[-1000:], "stderr": result.stderr[-1000:]}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--seconds", type=int, default=600)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cases", type=Path, default=HERE / "cases")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    cases = []
    for case in sorted(args.cases.glob("*.json")):
        data = json.loads(case.read_text())
        if data.get("adaptive_theorem_applies") is False:
            output = args.output / case.name
            if not output.exists():
                cases.append((case, output, args.seconds))
    with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(run, *case) for case in cases]
        for job in concurrent.futures.as_completed(jobs):
            print(json.dumps(job.result()), flush=True)

if __name__ == "__main__":
    main()
