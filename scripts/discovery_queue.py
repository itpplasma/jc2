"""Question-led discovery board. Work state never accepts mathematics."""
from __future__ import annotations
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re

STATES={"ready","active","blocked","parked","done"}
KINDS={"explore","prove","review"}

def load_json(path):
    def unique(pairs):
        out={}
        for k,v in pairs:
            if k in out: raise ValueError("duplicate JSON key: "+k)
            out[k]=v
        return out
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)

def safe_path(value):
    if not isinstance(value,str) or not value or "\\" in value or "\x00" in value:
        raise ValueError("invalid repository-relative path")
    p=Path(value)
    if p.is_absolute() or ".." in p.parts or ".git" in p.parts:
        raise ValueError("unsafe path: "+value)
    return p.as_posix()

def overlap(a,b):
    a,b=a.rstrip("/"),b.rstrip("/")
    return a==b or a.startswith(b+"/") or b.startswith(a+"/")

class DiscoveryQueue:
    def __init__(self,repo,accepted=None):
        self.repo=Path(repo).resolve()
        self.data=load_json(self.repo/"docs/discovery-queue.json")
        self.accepted=accepted or (lambda _x:False)
        if self.data.get("version")!=1: raise ValueError("unsupported discovery board")
        self.execution=self.data.get("execution",{})
        for k in ("max_leads","max_workers"):
            v=self.execution.get(k)
            if type(v) is not int or v<0: raise ValueError(k+" must be a nonnegative integer")
        self.items={}
        for item in self.data.get("items",[]):
            if not isinstance(item,dict): raise ValueError("question must be an object")
            key=item.get("id")
            if not isinstance(key,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*",key):
                raise ValueError("invalid question id")
            if key in self.items: raise ValueError("duplicate question id: "+key)
            if item.get("state") not in STATES or item.get("kind") not in KINDS:
                raise ValueError(key+": invalid state/kind")
            for f in ("question","next_step","stop_when","output"):
                if not isinstance(item.get(f),str) or not item[f].strip():
                    raise ValueError(key+": missing "+f)
            item["output"]=safe_path(item["output"])
            if not item["output"].startswith(("research/experiments/","research/jobs/")):
                raise ValueError(key+": output is not an owned research subtree")
            if not (self.repo/item["output"]).resolve().is_relative_to(self.repo):
                raise ValueError(key+": output escapes repository")
            for f in ("after","requires","context","wait_for_runtime","assumptions"):
                vals=item.get(f,[])
                if not isinstance(vals,list) or any(not isinstance(v,str) or not v for v in vals):
                    raise ValueError(key+": invalid "+f)
            if any(k in item for k in ("gate_accepted","mathematical_status","success_probability")):
                raise ValueError(key+": work record cannot promote mathematics")
            workers=item.get("workers",1)
            if type(workers) is not int or workers<1: raise ValueError(key+": workers must be positive")
            self.items[key]=item
        for key,item in self.items.items():
            for dep in item.get("after",[]):
                if dep not in self.items: raise ValueError(key+": unknown logistical predecessor "+dep)

    def readiness(self,item):
        why=[]
        if item["state"]!="ready": why.append("work-state:"+item["state"])
        for dep in item.get("after",[]):
            if self.items[dep]["state"]!="done": why.append("unfinished-task:"+dep)
        for premise in item.get("requires",[]):
            if not self.accepted(premise): why.append("unaccepted-premise:"+premise)
        return {"id":item["id"],"runnable":not why,"blocked_by":why}

    def status(self):
        return {
            "selection_reason":self.data.get("selection_reason"),
            "work_states":dict(Counter(x["state"] for x in self.items.values())),
            "questions":[self.readiness(x) for x in self.items.values()],
            "execution_ceiling":self.execution,
            "mathematical_status":"see docs/proof-graph.yaml",
            "agents_launched":0,"reservations_made":0
        }

    def capsule(self,key):
        if key not in self.items: raise ValueError("unknown current question: "+key)
        return {"item":self.items[key],"readiness":self.readiness(self.items[key]),
                "instruction":"Choose the method. Preserve hypotheses, scope, provenance and ownership. Report result and residual; do not promote claims automatically."}

    def observe(self,path):
        if path is None: return None
        d=load_json(path)
        if not isinstance(d,dict) or not isinstance(d.get("running"),list):
            raise ValueError("runtime must contain a complete running list")
        stamp=datetime.fromisoformat(str(d.get("observed_at","")).replace("Z","+00:00"))
        now=datetime.now(timezone.utc)
        if stamp.tzinfo is None or not -30 <= (now-stamp).total_seconds() <= 300:
            raise ValueError("runtime observation is stale or from the future")
        agents=set()
        for row in d["running"]:
            if not isinstance(row,dict) or any(not isinstance(row.get(f),str) or not row[f] for f in ("job","agent","lead","output")):
                raise ValueError("runtime rows require job, agent, lead, output")
            safe_path(row["output"])
            if row["agent"] in agents: raise ValueError("duplicate running agent")
            agents.add(row["agent"])
            if row["job"] in self.items and row["output"]!=self.items[row["job"]]["output"]:
                raise ValueError("runtime ownership differs from board for "+row["job"])
        return d

    def dispatch(self,runtime):
        base={"proposed":[],"agents_launched":0,"reservations_made":0,"runtime_observed":runtime is not None}
        if runtime is None:
            return {**base,"blocked_by":["fresh runtime/ownership observation required"]}
        running=runtime["running"]; busy={r["job"] for r in running}; owned=[r["output"] for r in running]
        caps=runtime.get("caps",{})
        worker_cap=min(self.execution["max_workers"],caps.get("workers_total",self.execution["max_workers"]))
        lead_cap=min(self.execution["max_leads"],caps.get("leads",self.execution["max_leads"]))
        slots=max(0,worker_cap-len(running)); leads={r["lead"] for r in running}
        lead_slots=max(0,lead_cap-len(leads)); selected=[]
        active_missing=[k for k,v in self.items.items() if v["state"]=="active" and k not in busy]
        if active_missing:
            return {**base,"blocked_by":["reconcile active work missing from runtime: "+", ".join(active_missing)]}
        for item in self.items.values():
            if item["id"] in busy or not self.readiness(item)["runnable"]: continue
            if set(item.get("wait_for_runtime",[])) & busy: continue
            if any(overlap(item["output"],p) for p in owned): continue
            if slots<=0 or lead_slots<=0: break
            n=min(item.get("workers",1),slots)
            selected.append({"id":item["id"],"workers":n,"output":item["output"],
                             "model":self.execution.get("model","Sol"),
                             "fresh_independent_reviewer_required":item["kind"]=="review"})
            owned.append(item["output"]); slots-=n; lead_slots-=1
        return {**base,"proposed":selected,"unused_worker_capacity":slots,
                "note":"Unused capacity is allowed. Proposals are not reservations or launches."}
