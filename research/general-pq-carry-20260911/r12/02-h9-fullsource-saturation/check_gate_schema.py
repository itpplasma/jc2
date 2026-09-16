#!/usr/bin/env python3
"""Reproduce the pinned gate's graph-schema failure; NOT the repository gate.

Source: scripts/gate.py blob 4ab66bc9e7f01868e0dbd5d167b3799531eb5ac5.
Its load_graph_nodes iterates data['nodes'], then calls is_live(n).
The pinned graph stores nodes as a mapping, so n is a string.
This standalone reproducer checks that exact first failing operation.
"""
import argparse
from pathlib import Path
import yaml

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graph',type=Path)
    args=parser.parse_args()
    data=yaml.safe_load(args.graph.read_text())
    assert isinstance(data['nodes'],dict), 'this reproducer is specific to the pinned mapping graph'
    def is_live(node: dict) -> bool:
        return 'OBSOLETE' not in node.get('execution','')
    for n in data.get('nodes',[]):
        is_live(n)

if __name__=='__main__':
    main()
