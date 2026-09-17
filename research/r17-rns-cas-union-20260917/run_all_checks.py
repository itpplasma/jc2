import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CHECKS = ["check_pilot.py", "check_cluster.py", "check_rns_overlap.py",
          "check_ground_truth.py"]
failed = 0
for name in CHECKS:
    print(f"=== {name}", flush=True)
    result = subprocess.run([sys.executable, str(BASE / name)], cwd=BASE)
    if result.returncode != 0:
        failed += 1
if failed:
    raise SystemExit(1)
print("ALL CHECKS PASS")
