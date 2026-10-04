#!/usr/bin/env python3
"""Question-led work, original ideas, and the separate mathematical evidence reader."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import subprocess
import sys
from yaml import YAMLError

SCRIPTS=str(Path(__file__).resolve().parent)
if SCRIPTS not in sys.path:
    sys.path.insert(0,SCRIPTS)

from discovery_queue import DiscoveryQueue
from idea_bank import legacy_job, search

REPO=Path(__file__).resolve().parent.parent

def __getattr__(name):
    if name=="State":
        from _proof_context_graph import State
        return State
    raise AttributeError(name)

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=REPO)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("status")
    p=sub.add_parser("dispatch"); p.add_argument("--runtime",type=Path)
    p=sub.add_parser("job"); p.add_argument("id")
    p=sub.add_parser("legacy-job"); p.add_argument("id")
    p=sub.add_parser("ideas"); p.add_argument("query",nargs="?",default=""); p.add_argument("--limit",type=int,default=20)
    sub.add_parser("validate")
    sub.add_parser("graph",add_help=False)
    args,rest=parser.parse_known_args(argv)
    try:
        if args.command=="graph":
            from _proof_context_graph import main as graph_main
            return graph_main(["--repo",str(args.repo),*rest])
        if rest:
            parser.error("unrecognized arguments: "+" ".join(rest))
        if args.command=="ideas":
            out=search(args.repo,args.query,args.limit)
        elif args.command=="legacy-job":
            out=legacy_job(args.repo,args.id)
        else:
            state=None
            def accepted(key):
                nonlocal state
                if state is None:
                    from _proof_context_graph import State
                    state=State(args.repo,args.repo/"docs/proof-graph.yaml")
                return state.accepted(key)
            queue=DiscoveryQueue(args.repo,accepted)
            if args.command=="status":
                out=queue.status()
            elif args.command=="job":
                out=queue.capsule(args.id)
            elif args.command=="dispatch":
                out=queue.dispatch(queue.observe(args.runtime))
            else:
                if state is None:
                    from _proof_context_graph import State
                    state=State(args.repo,args.repo/"docs/proof-graph.yaml")
                out=state.validate()
                out["discovery"]=queue.status()
        print(json.dumps(out,indent=2,ensure_ascii=False))
        return 2 if isinstance(out,dict) and out.get("errors") else 0
    except (ValueError,KeyError,TypeError,OSError,YAMLError,subprocess.SubprocessError) as exc:
        print("proof_context: "+str(exc),file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
