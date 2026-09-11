from __future__ import annotations

from dataclasses import dataclass
from importlib import util as importlib_util
from pathlib import Path
from typing import Any, Iterable
import json
import subprocess
import sys
import time


@dataclass(frozen=True)
class ReplayResult:
    model: str
    total: int
    passed: int
    failures: tuple[dict[str, Any], ...]
    elapsed_s: float

    @property
    def ok(self) -> bool:
        return not self.failures

    def as_dict(self) -> dict[str, Any]:
        return {
            "model": self.model,
            "total": self.total,
            "passed": self.passed,
            "failures": list(self.failures),
            "elapsed_s": round(self.elapsed_s, 6),
            "ok": self.ok,
        }


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def game_root() -> Path:
    return Path(__file__).resolve().parent


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def source_state(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    root = repo_root()
    rows: list[dict[str, Any]] = []
    for item in snapshot.get("authoritative_sources", []):
        path = item["path"]
        expected = item["last_commit"]
        if not (root / path).exists():
            rows.append({"path": path, "ok": False, "reason": "missing"})
            continue
        proc = subprocess.run(
            ["git", "log", "-1", "--format=%H", "--", path],
            cwd=root,
            text=True,
            capture_output=True,
        )
        actual = proc.stdout.strip() if proc.returncode == 0 else ""
        rows.append({
            "path": path,
            "expected_last_commit": expected,
            "actual_last_commit": actual,
            "ok": actual == expected,
        })
    return rows


def assert_snapshot_fresh(snapshot: dict[str, Any]) -> None:
    stale = [row for row in source_state(snapshot) if not row["ok"]]
    if stale:
        detail = ", ".join(row["path"] for row in stale)
        raise RuntimeError(
            "research/game/snapshot.json is stale relative to authoritative state: "
            + detail
            + ". Read the authoritative state, refresh the projection, and rerun fast."
        )


def load_model(name: str):
    path = game_root() / "models" / f"{name}.py"
    if not path.exists():
        raise FileNotFoundError(f"unknown model {name!r}: {path}")
    spec = importlib_util.spec_from_file_location(f"research_game_model_{name}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load model {name!r}")
    module = importlib_util.module_from_spec(spec)
    model_dir = str(path.parent)
    added = model_dir not in sys.path
    if added:
        sys.path.insert(0, model_dir)
    try:
        spec.loader.exec_module(module)
    finally:
        if added:
            sys.path.remove(model_dir)
    if not hasattr(module, "predict"):
        raise AttributeError(f"model {name!r} has no predict(case) function")
    return module


def _compare(expected: Any, predicted: Any, path: str = "$") -> list[str]:
    errors: list[str] = []
    if isinstance(expected, dict):
        if not isinstance(predicted, dict):
            return [f"{path}: expected object, got {type(predicted).__name__}"]
        for key, value in expected.items():
            if key not in predicted:
                errors.append(f"{path}.{key}: missing prediction")
            else:
                errors.extend(_compare(value, predicted[key], f"{path}.{key}"))
        return errors
    if isinstance(expected, list):
        if not isinstance(predicted, list):
            return [f"{path}: expected list, got {type(predicted).__name__}"]
        if len(expected) != len(predicted):
            return [f"{path}: expected length {len(expected)}, got {len(predicted)}"]
        for i, (left, right) in enumerate(zip(expected, predicted)):
            errors.extend(_compare(left, right, f"{path}[{i}]"))
        return errors
    if expected != predicted:
        errors.append(f"{path}: expected {expected!r}, got {predicted!r}")
    return errors


def replay(model_name: str, controls: Iterable[dict[str, Any]]) -> ReplayResult:
    model = load_model(model_name)
    start = time.perf_counter()
    failures: list[dict[str, Any]] = []
    total = passed = 0
    for control in controls:
        if model_name not in control.get("models", [model_name]):
            continue
        total += 1
        prediction = model.predict(control["case"])
        errors = _compare(control["observation"], prediction)
        if errors:
            failures.append({
                "id": control["id"],
                "evidence": control["evidence"],
                "source": control["source"],
                "errors": errors,
                "prediction": prediction,
            })
        else:
            passed += 1
    return ReplayResult(model_name, total, passed, tuple(failures), time.perf_counter() - start)


def load_candidate_cases() -> list[dict[str, Any]]:
    cases: list[dict[str, Any]] = []
    for path in sorted((game_root() / "cases").glob("*.py")):
        if path.name.startswith("_"):
            continue
        spec = importlib_util.spec_from_file_location(f"research_game_case_{path.stem}", path)
        if spec is None or spec.loader is None:
            continue
        module = importlib_util.module_from_spec(spec)
        spec.loader.exec_module(module)
        cases.extend(getattr(module, "CASES", []))
    return sorted(cases, key=lambda x: (x.get("cost", 10**9), x.get("id", "")))


def discriminate(model_a: str, model_b: str) -> dict[str, Any]:
    left, right = load_model(model_a), load_model(model_b)
    for case in load_candidate_cases():
        pa, pb = left.predict(case), right.predict(case)
        if pa != pb:
            return {"found": True, "case": case, "prediction_a": pa, "prediction_b": pb}
    return {"found": False}


def run_commands(commands: Iterable[list[str]]) -> dict[str, Any]:
    root = repo_root()
    records: list[dict[str, Any]] = []
    ok = True
    start = time.perf_counter()
    for argv in commands:
        t0 = time.perf_counter()
        proc = subprocess.run(argv, cwd=root, text=True, capture_output=True)
        records.append({
            "argv": argv,
            "returncode": proc.returncode,
            "elapsed_s": round(time.perf_counter() - t0, 6),
            "stdout": proc.stdout[-4000:],
            "stderr": proc.stderr[-4000:],
        })
        if proc.returncode != 0:
            ok = False
            break
    return {"ok": ok, "elapsed_s": round(time.perf_counter() - start, 6), "commands": records}


def write_json(data: Any) -> None:
    json.dump(data, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
