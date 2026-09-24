#!/usr/bin/env python3
"""Public proof queries plus lane-concentrated Luna execution queries.

--map/--node/--history retain the original mathematical query engine.
--dispatch/--job/--lane/--queue-health expose source-scoped 7x7 work capsules.
Dispatch is a read-only proposal, never a report that agents were launched.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import sys

SCRIPTS = str(Path(__file__).resolve().parent)
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
import _proof_context_graph as graph_engine
from _proof_context_graph import *  # Preserve the established import API.
from lane_queue import LaneQueue
import lane_queue as execution

GraphState = graph_engine.State


class State(GraphState):
    def __init__(self, repo=graph_engine.REPO, graph=graph_engine.GRAPH_PATH):
        super().__init__(repo, graph)
        self.lane_queue = None
        if self.queue.get('execution', {}).get('mode') == 'lane-depth':
            self.lane_queue = LaneQueue(self)
            # Compatibility projections, derived rather than duplicated in PLAN.
            self.queue.update(self.lane_queue.graph_allocations())

    def working_set(self):
        out = super().working_set()
        if self.lane_queue:
            prefix = self.lane_queue.bank['output_prefix']
            out['keep_prefixes'] = list(dict.fromkeys(out['keep_prefixes'] + [prefix]))
        return out

    def validate(self):
        out = super().validate()
        if self.lane_queue:
            q = self.lane_queue.validate()
            out['errors'] += q['errors']
            out['execution_queue'] = q
        return out


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    selector = argparse.ArgumentParser(add_help=False)
    selector.add_argument('--repo', type=Path, default=graph_engine.REPO)
    selector.add_argument('--graph', type=Path)
    a, _ = selector.parse_known_args(args)
    try:
        st = State(a.repo, a.graph or a.repo / 'docs/proof-graph.yaml')
        explicit = {'--lane', '--job', '--jobs', '--dispatch', '--queue-health', '--queue-validate', '--runtime'}
        old_execution = {'--ready', '--parallel', '--replenish'}
        flags = {x.split('=', 1)[0] for x in args if x.startswith('--')}
        if flags & explicit or (st.lane_queue and flags & old_execution):
            if not st.lane_queue: raise ValueError('No lane-depth policy in PLAN')
            return execution.main(st, args)
        # Existing proof tests/queries retain their logic. Only derived allocation changes.
        saved = graph_engine.State
        graph_engine.State = State
        try:
            return graph_engine.main(args)
        finally:
            graph_engine.State = saved
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print('proof_context: ' + str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
