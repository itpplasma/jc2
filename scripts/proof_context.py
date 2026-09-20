#!/usr/bin/env python3
"""Read scoped proof records; report indexing defects, never certify a proof."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
from typing import Any
import yaml

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / 'docs' / 'proof-graph.yaml'
DISPLAY_FIELDS = ('id','status','statement','result','missing','boundary',
                  'depends_on','proof_depends_on','applicability_depends_on',
                  'review','files','file')
DEPENDENCY_FIELDS = ('depends_on','proof_depends_on','applicability_depends_on')


def load_graph(path: Path = GRAPH_PATH) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError(f'{path} did not parse to a mapping')
    return data


def records(data: dict[str, Any]):
    """Also expose node-grade records misplaced in blocked_inferences.

    Indexing a record neither moves it nor changes its evidence status.
    Ordinary blocked-inference entries remain outside the node index.
    """
    for container in ('nodes', 'blocked_inferences'):
        values = data.get(container, []) or []
        if not isinstance(values, list):
            raise ValueError(f'{container} must be a list')
        for value in values:
            if not isinstance(value, dict):
                if container == 'nodes':
                    raise ValueError('nodes contains a non-mapping record')
                continue
            if container != 'nodes' and not all(k in value for k in ('id','status','statement')):
                continue
            node_id = value.get('id')
            if not isinstance(node_id, str) or not node_id.strip():
                raise ValueError(f'{container} contains a missing/non-string node id')
            yield container, node_id, value


def index_nodes(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    out = {}
    for container, node_id, node in records(data):
        if node_id in out:
            raise ValueError(f'duplicate proof-graph node id: {node_id} ({container})')
        out[node_id] = node
    return out


def dependencies(node: dict[str, Any]) -> list[str]:
    result = []
    for key in DEPENDENCY_FIELDS:
        values = node.get(key, []) or []:
            pass
        result.extend(values)
    return list(dict.fromkeys(result))
