"""Search original idea records and read legacy jobs without reviving their scheduler."""
from __future__ import annotations
import fnmatch, hashlib, json, re, subprocess
from pathlib import Path
import yaml
from discovery_queue import load_json, safe_path

def tracked(repo):
    p=subprocess.run(["git","-C",str(repo),"ls-files","-z"],capture_output=True,check=True,timeout=30)
    return [x.decode() for x in p.stdout.split(b"\0") if x]

def search(repo,query="",limit=20):
    repo=Path(repo).resolve(); cfg=load_json(repo/"docs/idea-sources.json")
    globs=cfg.get("globs",[]); terms=[t.casefold() for t in re.findall(r"\S+",query)]
    matches=[]; warnings=[]; scanned=0
    for name in tracked(repo):
        if not any(fnmatch.fnmatchcase(name,g) for g in globs): continue
        path=(repo/name)
        try:
            raw=path.read_bytes()
            if len(raw)>2_000_000: raise ValueError("source exceeds 2 MB")
            text=raw.decode("utf-8")
        except Exception as exc:
            warnings.append(name+": "+str(exc)); continue
        scanned+=1; digest=hashlib.sha256(raw).hexdigest()
        lines=text.splitlines()
        if name.endswith(".jsonl"):
            windows=[(i+1,i+1,line) for i,line in enumerate(lines) if line.strip()]
        else:
            windows=[(i+1,min(i+24,len(lines)),"\n".join(lines[i:i+24])) for i in range(0,len(lines),12)]
        for a,b,excerpt in windows:
            if terms and not all(t in excerpt.casefold() for t in terms): continue
            matches.append({"path":name,"lines":[a,b],"content_sha256":digest,
                            "excerpt":excerpt[:1800],"acceptance":"not evaluated; consult original proof/review"})
            if len(matches)>=limit: break
        if len(matches)>=limit: break
    return {"matches":matches,"documents_scanned":scanned,"warnings":warnings,
            "proofs_accepted":0,"scope":"configured tracked idea/evidence sources"}

class UniqueYAML(yaml.SafeLoader):
    def construct_mapping(self,node,deep=False):
        self.flatten_mapping(node); out={}
        for k,v in node.value:
            key=self.construct_object(k,deep=deep)
            if key in out: raise ValueError("duplicate YAML key: "+str(key))
            out[key]=self.construct_object(v,deep=deep)
        return out

def legacy_job(repo,key):
    parts=key.split("/")
    if len(parts)!=3: raise ValueError("legacy job requires LANE/PACKAGE/JOB")
    lane_id,pkg_id,job_id=parts; repo=Path(repo).resolve()
    index=yaml.load((repo/"docs/lane-queue.yaml").read_text(),Loader=UniqueYAML)
    if lane_id not in index.get("lanes",{}): raise ValueError("unknown legacy lane: "+lane_id)
    rel=safe_path(index["lanes"][lane_id]); path=repo/rel; raw=path.read_bytes()
    lane=yaml.load(raw,Loader=UniqueYAML)
    for pkg in lane.get("packages",[]):
        if pkg.get("id")==pkg_id and job_id in pkg.get("jobs",{}):
            return {"id":key,"original_job":pkg["jobs"][job_id],"path":rel,
                    "content_sha256":hashlib.sha256(raw).hexdigest(),"dispatchable":False,
                    "role":"historical work/evidence; re-admit explicitly as a current question"}
    raise ValueError("unknown legacy job: "+key)
