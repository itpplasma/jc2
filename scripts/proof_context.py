#!/usr/bin/env python3
"""Small public entry point for JC2 research execution.

Commands:
  status                 show queue health and derived allocation summary
  dispatch [--runtime]   rank all runnable jobs by JC2 marginal gain
  job JOB_ID             print one complete execution capsule

Mathematical graph diagnostics remain internal in _proof_context_graph.py.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

SCRIPTS = str(Path(__file__).resolve().parent)
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import _proof_context_graph as graph_engine
from lane_queue import LaneQueue


class State(graph_engine.State):
    def __init__(self, repo=graph_engine.REPO, graph=graph_engine.GRAPH_PATH):
        super().__init__(repo, graph)
        if self.queue.get('execution', {}).get('mode') != 'marginal-gain':
            raise ValueError('PLAN must configure marginal-gain execution')
        self.lane_queue = LaneQueue(self)

    def validate(self):
        out = super().validate()
        q = self.lane_queue.validate()
        out['errors'] += q['errors']
        out['execution_queue'] = q
        return out


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    selector = argparse.ArgumentParser(add_help=False)
    selector.add_argument('--repo', type=Path, default=graph_engine.REPO)
    selector.add_argument('--graph', type=Path)
    known, _ = selector.parse_known_args(args)
    try:
        state = State(known.repo, known.graph or known.repo / 'docs/proof-graph.yaml')
        stripped = []
        skip = False
        for token in args:
            if skip:
                skip = False
                continue
            if token in {'--repo', '--graph'}:
                skip = True
                continue
            if token.startswith('--repo=') or token.startswith('--graph='):
                continue
            stripped.append(token)
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument('command', choices=('status', 'dispatch', 'job'))
        parser.add_argument('job_id', nargs='?')
        parser.add_argument('--runtime', type=Path)
        a = parser.parse_args(stripped)
        checks = state.lane_queue.validate()
        if checks['errors']:
            import yaml
            print(yaml.safe_dump({'errors': checks['errors']}, sort_keys=False))
            return 2
        if a.command == 'job':
            if not a.job_id: raise ValueError('job requires JOB_ID')
            out = state.lane_queue.capsule(a.job_id)
        elif a.command == 'dispatch':
            if a.job_id: raise ValueError('dispatch takes no JOB_ID')
            out = state.lane_queue.dispatch(state.lane_queue.runtime(a.runtime))
        else:
            if a.job_id: raise ValueError('status takes no JOB_ID')
            out = state.lane_queue.health(state.lane_queue.runtime(a.runtime))
        import yaml
        print(yaml.safe_dump(out, sort_keys=False, allow_unicode=True))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print('proof_context: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
