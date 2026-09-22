#!/usr/bin/env python3
"""Push gate for JC2: run only the checkers whose inputs actually changed.

Reads docs/proof-graph.yaml for the set of live, checker-bearing nodes and
scripts/frozen-checks.yaml for their recorded commands, file digests and
last result. A node whose recorded files still hash the same and whose
recorded result is PASS is reported FROZEN and skipped; everything else is
re-run. See scripts/README.md for usage.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

YAML_SAFE_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / "docs" / "proof-graph.yaml"
FROZEN_PATH = REPO / "scripts" / "frozen-checks.yaml"
LOG_DIR = REPO / "scripts" / "gate-logs"
DEFAULT_CWD = "research/general-pq-carry-20260911"
DEFAULT_CAP = 300
DEFAULT_JOBS = 8
FAST_TIER_SECONDS = 60
QUALIFYING_PREFIXES = ("PROVED-HERE", "INDEPENDENT", "AUTHOR", "EXACT", "CONDITIONAL",
                       "REFUTED")  # a refutation's witness must stay verified too
LOG_TAIL_BYTES = 20000


def node_files(node: dict) -> list[str]:
    if "file" in node:
        return [node["file"]]
    return list(node.get("files", []))


def is_live(node: dict) -> bool:
    return "OBSOLETE" not in node.get("execution", "")


def qualifies(node: dict) -> bool:
    status = node.get("status", "")
    return any(status.startswith(p) for p in QUALIFYING_PREFIXES)


def load_graph_nodes() -> dict[str, list[str]]:
    data = yaml.load(GRAPH_PATH.read_text(), Loader=YAML_SAFE_LOADER)
    out: dict[str, list[str]] = {}
    for n in data.get("nodes", []):
        if not is_live(n) or not qualifies(n):
            continue
        files = node_files(n)
        if any(f.endswith(".py") for f in files):
            out[n["id"]] = files
    return out


def load_frozen() -> dict:
    if not FROZEN_PATH.exists():
        return {}
    return yaml.load(FROZEN_PATH.read_text(), Loader=YAML_SAFE_LOADER) or {}


def save_frozen(updates: dict) -> None:
    """Replace only changed block entries, retaining unrelated registry bytes.

    Reject aliases and ambiguous layouts rather than risk changing another
    entry's meaning. Comments inside a rewritten entry belong to that entry;
    comments between entries and all untouched entries remain byte-for-byte.
    """
    original = FROZEN_PATH.read_bytes() if FROZEN_PATH.exists() else b""
    source = original.decode("utf-8")
    tokens = list(yaml.scan(source, Loader=YAML_SAFE_LOADER))
    if any(isinstance(token, (yaml.tokens.AnchorToken, yaml.tokens.AliasToken,
                              yaml.tokens.DirectiveToken, yaml.tokens.DocumentEndToken))
           for token in tokens):
        raise ValueError("Cannot freeze registry with anchors, aliases, directives or document-end markers")
    root = yaml.compose(source, Loader=YAML_SAFE_LOADER)
    current = yaml.load(source, Loader=YAML_SAFE_LOADER) or {}
    spans: dict[str, tuple[int, int]] = {}

    def leaf_end(node: yaml.Node) -> int:
        if isinstance(node, yaml.ScalarNode):
            return node.end_mark.index
        children = ([child for pair in node.value for child in pair]
                    if isinstance(node, yaml.MappingNode) else node.value)
        return max([node.start_mark.index] + [leaf_end(child) for child in children])

    if root is not None:
        if not isinstance(root, yaml.MappingNode) or root.flow_style:
            raise ValueError("Cannot freeze registry: expected a block mapping")
        for key, value in root.value:
            if (not isinstance(key, yaml.ScalarNode) or key.tag != "tag:yaml.org,2002:str"
                    or key.start_mark.column != 0 or key.value in spans
                    or not isinstance(value, yaml.MappingNode)):
                raise ValueError("Cannot freeze registry: ambiguous top-level entry")
            end = leaf_end(value)
            # Include the last content line, but not subsequent standalone comments.
            if end and source[end - 1] != "\n":
                newline = source.find("\n", end)
                end = len(source) if newline < 0 else newline + 1
            spans[key.value] = (key.start_mark.index, end)
    changed = {key: value for key, value in updates.items()
               if key not in current or current[key] != value}
    result = source
    replacements = []
    for key, value in changed.items():
        rendered = yaml.safe_dump({key: value}, sort_keys=True, width=100)
        if key in spans:
            start, end = spans[key]
            replacements.append((start, end, rendered))
        else:
            if result and not result.endswith("\n"):
                result += "\n"
            result += rendered
    for start, end, rendered in sorted(replacements, reverse=True):
        result = result[:start] + rendered + result[end:]
    expected = {**current, **updates}
    if yaml.load(result, Loader=YAML_SAFE_LOADER) != expected:
        raise ValueError("Cannot freeze registry: entry replacement changed unrelated data")
    if FROZEN_PATH.exists() and FROZEN_PATH.read_bytes() != original:
        raise RuntimeError("Registry changed while preparing freeze; retry")
    if changed:
        FROZEN_PATH.write_bytes(result.encode("utf-8"))


def sha256_of(path: Path) -> str | None:
    if not path.exists():
        return None
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def check_set(graph_files: list[str], entry: dict | None) -> list[str]:
    """Graph-declared files plus the entry's own extra_files (checkers,
    oracle drivers, saved-system JSON, ... not named in the graph node)."""
    files = set(graph_files)
    if entry:
        files.update(entry.get("extra_files", []))
    return sorted(files)


def current_digests(
    files: list[str],
    cache: dict[str, tuple[tuple[int, int, int, int, int] | None, str | None]] | None = None,
) -> dict[str, str | None]:
    """Hash the requested files, reusing unchanged files within one gate pass.

    The stat signature is checked before reusing a digest so an in-progress
    edit does not silently make a later entry inherit an older file hash. The
    cache is used only while deciding which entries to run; post-run freezing
    deliberately requests fresh digests because checkers may write artifacts.
    """
    out: dict[str, str | None] = {}
    for f in files:
        path = REPO / f
        try:
            stat = path.stat()
            signature = (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns)
        except FileNotFoundError:
            signature = None
        if cache is not None and f in cache and cache[f][0] == signature:
            out[f] = cache[f][1]
            continue
        digest = sha256_of(path)
        out[f] = digest
        if cache is not None:
            cache[f] = (signature, digest)
    return out


def digests_match(
    entry: dict,
    files: list[str],
    cache: dict[str, tuple[tuple[int, int, int, int, int] | None, str | None]] | None = None,
) -> bool:
    recorded = entry.get("files", {})
    current = current_digests(files, cache)
    if set(recorded.keys()) != set(current.keys()):
        return False
    return all(recorded[f] == current[f] for f in files)


def run_entry(entry_id: str, entry: dict, cap: float) -> tuple[str, float, str]:
    """Run every command of one entry sequentially under a shared cap."""
    cwd = REPO / entry.get("cwd", DEFAULT_CWD)
    commands = entry.get("command", [])
    expect = entry.get("expect")
    start = time.time()
    transcript: list[str] = []
    all_stdout: list[str] = []
    result = "PASS"
    for cmd in commands:
        remaining = cap - (time.time() - start)
        if remaining <= 0:
            result = "TIMEOUT"
            transcript.append(f"$ {cmd}\n[not started: cap exhausted]\n")
            break
        try:
            proc = subprocess.run(
                cmd, shell=True, cwd=str(cwd), capture_output=True, text=True,
                timeout=remaining,
            )
        except subprocess.TimeoutExpired as exc:
            out = (exc.stdout or "")
            err = (exc.stderr or "")
            transcript.append(f"$ {cmd}\n{out}\n{err}\n[TIMEOUT after {remaining:.1f}s]\n")
            result = "TIMEOUT"
            break
        transcript.append(f"$ {cmd}\n{proc.stdout}\n{proc.stderr}\n")
        all_stdout.append(proc.stdout)
        if proc.returncode != 0:
            result = "FAIL"
            break
    else:
        # every command exited 0: the expect regex, if any, is checked once
        # against the concatenation of all commands' stdout (a command with
        # no output of its own, e.g. "mkdir -p", must not fail the entry).
        if expect and not re.search(expect, "\n".join(all_stdout)):
            result = "FAIL"
            transcript.append(f"[expect regex not found: {expect!r}]\n")
    elapsed = time.time() - start
    text = "\n".join(transcript)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (LOG_DIR / f"{entry_id}.log").write_text(text[-LOG_TAIL_BYTES:])
    return result, elapsed, text


def changed_yaml_json_files() -> list[str]:
    files: set[str] = set()
    try:
        out = subprocess.run(
            ["git", "diff", "--name-only", "origin/main"],
            cwd=REPO, capture_output=True, text=True, timeout=30,
        )
        files.update(line.strip() for line in out.stdout.splitlines() if line.strip())
    except Exception:
        pass
    try:
        out = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all"],
            cwd=REPO, capture_output=True, text=True, timeout=30,
        )
        for line in out.stdout.splitlines():
            path = line[3:].strip()
            if path:
                files.add(path)
    except Exception:
        pass
    return sorted(f for f in files if f.endswith((".yaml", ".yml", ".json")) and (REPO / f).is_file())


def run_drift_check() -> tuple[bool, str]:
    """Structural guards: single dashboard, no diary, live graph, verified citations."""
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "drift_check.py")],
        cwd=REPO, capture_output=True, text=True, timeout=120,
    )
    return proc.returncode == 0, proc.stdout + proc.stderr


def run_evidence_consistency() -> tuple[bool, str]:
    """Non-strict docs/proof-graph.yaml <-> scripts/frozen-checks.yaml audit
    (scripts/check_evidence_consistency.py). ERRORs fail the gate; WARNINGs
    are printed but never do (run with --strict separately to also fail on
    active-class WARNINGs, e.g. before a release)."""
    proc = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "check_evidence_consistency.py"), "--verbose"],
        cwd=REPO, capture_output=True, text=True, timeout=60,
    )
    return proc.returncode == 0, proc.stdout + proc.stderr


def validate_yaml_json() -> list[str]:
    errors = []
    for f in changed_yaml_json_files():
        path = REPO / f
        try:
            if f.endswith((".yaml", ".yml")):
                yaml.load(path.read_text(), Loader=YAML_SAFE_LOADER)
            else:
                json.loads(path.read_text())
        except Exception as exc:
            errors.append(f"{f}: {exc}")
    return errors


def build_proof_map() -> tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, "docs/proof-map/build_proof_map.py", "--build"],
        cwd=REPO, capture_output=True, text=True, timeout=180,
    )
    out = proc.stdout + proc.stderr
    ok = proc.returncode == 0 and re.search(r"\b0 errors\b", out) is not None
    return ok, out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--freeze", action="store_true", help="record digests of passing runs")
    ap.add_argument("--all", action="store_true", help="rerun every entry regardless of digests")
    ap.add_argument("--only", help="comma-separated list of node ids to consider")
    ap.add_argument("--fast", action="store_true", help="smoke tier: only entries frozen at <60s")
    ap.add_argument("--list", action="store_true", help="print the table without running anything")
    output = ap.add_mutually_exclusive_group()
    output.add_argument("--summary", action="store_true", default=True, help="print state counts (default)")
    output.add_argument("--verbose", dest="summary", action="store_false", help="print full per-node output and diagnostics")
    ap.add_argument("--jobs", type=int, default=DEFAULT_JOBS)
    ap.add_argument("--cap", type=float, default=DEFAULT_CAP, help="per-entry seconds cap")
    args = ap.parse_args()

    graph_nodes = load_graph_nodes()
    frozen = load_frozen()

    only = set(args.only.split(",")) if args.only else None
    node_ids = sorted(graph_nodes) if only is None else sorted(only & set(graph_nodes))

    unfrozen = [nid for nid in node_ids if nid not in frozen]
    known_ids = [nid for nid in node_ids if nid in frozen]

    to_run: list[str] = []
    rows: dict[str, tuple[str, float]] = {}
    digest_cache: dict[str, tuple[tuple[int, int, int, int, int] | None, str | None]] = {}

    for nid in known_ids:
        entry = frozen[nid]
        files = check_set(graph_nodes[nid], entry)
        frozen_ok = (
            not args.all
            and entry.get("result") == "PASS"
            and digests_match(entry, files, digest_cache)
        )
        if args.fast and entry.get("seconds", 1e9) >= FAST_TIER_SECONDS:
            rows[nid] = ("SKIPPED-SLOW", entry.get("seconds", 0.0))
            continue
        if frozen_ok:
            rows[nid] = ("FROZEN", entry.get("seconds", 0.0))
        else:
            to_run.append(nid)

    if args.list:
        for nid in to_run:
            rows[nid] = ("WOULD-RUN", frozen.get(nid, {}).get("seconds", 0.0))
        if args.summary:
            print_summary(rows, unfrozen)
            for nid in to_run:
                print(f"WOULD-RUN {nid}")
        else:
            print_table(rows, unfrozen)
        return 0

    updates: dict[str, dict] = {}
    if to_run:
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            futures = {
                pool.submit(run_entry, nid, frozen[nid], frozen[nid].get("cap_seconds", args.cap)): nid
                for nid in to_run
            }
            for fut in concurrent.futures.as_completed(futures):
                nid = futures[fut]
                result, elapsed, _text = fut.result()
                rows[nid] = (result, elapsed)
                if not args.summary or result != "PASS":
                    print(f"RAN     {nid} {result} {elapsed:.1f}s", flush=True)
                if args.freeze and result == "PASS":
                    files = check_set(graph_nodes[nid], frozen[nid])
                    updates[nid] = {
                        **frozen[nid],
                        "files": current_digests(files),
                        "result": "PASS",
                        "seconds": round(elapsed, 2),
                        "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                        "provenance": "gate-run",
                    }

    if not args.summary:
        for nid in known_ids:
            if nid in rows and rows[nid][0] == "FROZEN":
                print(f"FROZEN  {nid}")

        for nid in unfrozen:
            print(f"UNFROZEN {nid} (no scripts/frozen-checks.yaml entry; checker not gated)")

    if updates:
        frozen.update(updates)
        save_frozen(updates)

    validation_errors = validate_yaml_json()
    for e in validation_errors:
        print(f"VALIDATION-ERROR {e}")

    map_ok, map_out = build_proof_map()
    if not map_ok:
        print("PROOF-MAP-ERROR")
        print(map_out[-4000:])

    drift_ok, drift_out = run_drift_check()
    if not drift_ok:
        print(drift_out.strip())

    evidence_ok, evidence_out = run_evidence_consistency()
    if args.summary:
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        evidence_log = LOG_DIR / "evidence-consistency.log"
        evidence_log.write_text(evidence_out)
        evidence_lines = evidence_out.splitlines()
        for line in evidence_lines:
            if line.startswith(("ERRORS:", "WARNINGS:")):
                print(line)
        error_lines = [line for line in evidence_lines if line.lstrip().startswith("ERROR ")]
        for line in error_lines[:5]:
            print(line)
        if len(error_lines) > 5:
            print(f"  ... {len(error_lines) - 5} more evidence errors in log")
        if not evidence_ok and not error_lines:
            print("\n".join(evidence_lines[-5:]))
        print(f"Evidence diagnostics: {evidence_log}")
    else:
        print(evidence_out.strip())

    if args.summary:
        print_summary(rows, unfrozen)
    else:
        print_table(rows, unfrozen)

    failed = [nid for nid, (state, _s) in rows.items() if state in ("FAIL", "TIMEOUT")]
    ok = not failed and not validation_errors and map_ok and drift_ok and evidence_ok
    if not ok:
        print("\nGATE FAILED")
        if failed:
            print("  failing/timed-out entries:", ", ".join(sorted(failed)))
        if validation_errors:
            print("  YAML/JSON validation errors:", len(validation_errors))
        if not map_ok:
            print("  proof map build failed")
        if not evidence_ok:
            print("  evidence consistency check found ERRORs (scripts/check_evidence_consistency.py)")
        if not drift_ok:
            print("  structural drift check failed (scripts/drift_check.py)")
    return 0 if ok else 1


def print_summary(rows: dict[str, tuple[str, float]], unfrozen: list[str]) -> None:
    counts: dict[str, int] = {}
    for state, _seconds in rows.values():
        counts[state] = counts.get(state, 0) + 1
    if unfrozen:
        counts["UNFROZEN"] = len(unfrozen)
    print("Gate states: " + (", ".join(f"{state}={count}" for state, count in sorted(counts.items())) or "no entries"))
    if unfrozen:
        print("UNFROZEN entries have no registry entry; their checkers are not gated.")


def print_table(rows: dict[str, tuple[str, float]], unfrozen: list[str]) -> None:
    print("\nid                                                                 state          seconds")
    for nid in sorted(rows):
        state, seconds = rows[nid]
        print(f"{nid:<66} {state:<14} {seconds:>7.1f}")
    for nid in unfrozen:
        print(f"{nid:<66} {'UNFROZEN':<14} {'-':>7}")


if __name__ == "__main__":
    sys.exit(main())
