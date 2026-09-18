#!/usr/bin/env python3
"""Print compact, task-scoped context from the canonical JC2 proof graph."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / "docs" / "proof-graph.yaml"
DISPLAY_FIELDS = (
    "id",
    "status",
    "statement",
    "result",
    "missing",
    "boundary",
    "depends_on",
    "review",
    "files",
    "file",
)


def load_graph() -> dict[str, Any]:
    data = yaml.safe_load(GRAPH_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise SystemExit(f"{GRAPH_PATH} did not parse to a mapping")
    return data


def index_nodes(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for node in data.get("nodes", []):
        node_id = node.get("id")
        if node_id:
            out[str(node_id)] = node
    return out


def dependency_closure(
    selected: set[str],
    nodes: dict[str, dict[str, Any]],
    depth: int,
) -> set[str]:
    result = set(selected)
    frontier = set(selected)
    for _ in range(depth):
        nxt: set[str] = set()
        for node_id in frontier:
            node = nodes.get(node_id, {})
            for dep in node.get("depends_on", []) or []:
                dep = str(dep)
                if dep in nodes and dep not in result:
                    nxt.add(dep)
        result.update(nxt)
        frontier = nxt
        if not frontier:
            break
    return result


def compact_node(node: dict[str, Any]) -> dict[str, Any]:
    return {key: node[key] for key in DISPLAY_FIELDS if key in node}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--frontier",
        action="store_true",
        help="select the canonical primary frontier from graph metadata",
    )
    parser.add_argument(
        "--counterexample-frontier",
        action="store_true",
        help="also select the graph's mathematical-counterexample frontier",
    )
    parser.add_argument(
        "--node",
        action="append",
        default=[],
        help="select an exact node id; repeat for several nodes",
    )
    parser.add_argument(
        "--status",
        help="select nodes whose status equals this value",
    )
    parser.add_argument(
        "--deps",
        type=int,
        default=0,
        help="include this many dependency levels (default: 0)",
    )
    parser.add_argument(
        "--list-files",
        action="store_true",
        help="print only unique source/checker paths from selected nodes",
    )
    args = parser.parse_args()

    if args.deps < 0:
        parser.error("--deps must be nonnegative")

    data = load_graph()
    metadata = data.get("metadata", {}) or {}
    nodes = index_nodes(data)
    selected: set[str] = set(args.node)

    if args.frontier:
        node_id = metadata.get("primary_frontier")
        if node_id:
            selected.add(str(node_id))

    if args.counterexample_frontier:
        node_id = metadata.get("counterexample_frontier")
        if node_id:
            selected.add(str(node_id))

    if args.status:
        selected.update(
            node_id
            for node_id, node in nodes.items()
            if str(node.get("status", "")) == args.status
        )

    if not selected:
        parser.error("select --frontier, --counterexample-frontier, --node, or --status")

    unknown = sorted(node_id for node_id in selected if node_id not in nodes)
    if unknown:
        raise SystemExit("unknown proof-graph node(s): " + ", ".join(unknown))

    selected = dependency_closure(selected, nodes, args.deps)

    if args.list_files:
        files: set[str] = set()
        for node_id in selected:
            node = nodes[node_id]
            if node.get("file"):
                files.add(str(node["file"]))
            for path in node.get("files", []) or []:
                files.add(str(path))
        for path in sorted(files):
            print(path)
        return 0

    summary = {
        "graph": str(GRAPH_PATH.relative_to(REPO)),
        "repository_status": metadata.get("repository_status"),
        "primary_frontier": metadata.get("primary_frontier"),
        "selected_nodes": [
            compact_node(nodes[node_id]) for node_id in sorted(selected)
        ],
    }
    print(yaml.safe_dump(summary, sort_keys=False, width=100).rstrip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
