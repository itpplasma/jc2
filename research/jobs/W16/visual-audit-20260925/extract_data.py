#!/usr/bin/env python3
"""Freeze local/Git evidence, then extract tables without executing source tools.

First run: python3 extract_data.py --capture --base COMMIT
Replay:    python3 extract_data.py
The replay uses only bytes inside raw/ and source-manifest.json.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DATA = HERE / 'data'
W16 = 'research/jobs/W16/'
MOD = W16 + 'strict-delayed/nonpower-rigidity/modular-certificate-20260925/'
NIL = W16 + 'strict-delayed/nonpower-rigidity/nilpotence-membership-20260925/'
DEL = W16 + 'strict-delta-one/exact-profile-delta1-20260925/'
CHAR = W16 + 'uniform-chart-exact-j/kummer-character-forcing/'

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)

def dump(name, obj):
    (DATA / name).write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

def table(name, rows, fields=None):
    if fields is None:
        fields = list(dict.fromkeys(k for row in rows for k in row))
    with (DATA / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def capture(base):
    base = git('rev-parse', base).decode().strip()
    commits = git('rev-list', '--first-parent', '-n', '24', base, '--',
                  'docs/proof-graph.yaml', 'docs/queue', 'docs/lane-queue.yaml').decode().split()
    commits.reverse()
    if base not in commits:
        commits.append(base)
    manifest = dict(base=base, captured_utc=datetime.now(timezone.utc).isoformat(),
                    history_filter='last 24 first-parent graph/queue-changing commits; append base if needed',
                    commits=[], sources=[])
    def save(kind, path, raw, commit=None):
        dest = HERE / 'raw' / (commit if commit else kind) / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        st = (ROOT/path).stat() if (ROOT/path).exists() else None
        manifest['sources'].append(dict(kind=kind, path=path, commit=commit,
            raw=str(dest.relative_to(HERE)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
            local_mtime_utc=datetime.fromtimestamp(st.st_mtime, timezone.utc).isoformat() if st else None))
    for c in commits:
        meta = git('show', '-s', '--format=%H%n%cI%n%s', c).decode().splitlines()
        manifest['commits'].append(dict(commit=meta[0], committed_at=meta[1], subject=meta[2]))
        names = git('ls-tree', '-r', '--name-only', c, 'docs/queue').decode().splitlines()
        for p in ['docs/proof-graph.yaml', 'docs/lane-queue.yaml', *names]:
            save('git', p, git('show', c+':'+p), c)
    for p in ['docs/target.md','PLAN.md','AGENTS.md','docs/agent/mathematical-contract.md']:
        save('git', p, git('show', base+':'+p), base)
    paths = [MOD+'runs.json', NIL+'runs.json', NIL+'radical_quotient.json',
        NIL+'unsaturated_radical_quotient.sing', NIL+'inputs/fixed_profile_system.sing',
        NIL+'inputs/modular-certificate-20260925/unit_elimination.json',
        W16+'strict-delayed/exact-saturation-certificate/continuation-20260925/runs.json',
        W16+'strategy-astra-max-20260925/data/exactness-profiles.json',
        W16+'strategy-astra-max-20260925/data/trial-metadata.json']
    for p in [MOD,NIL,DEL,W16+'inverse-consumer/multichart-gluing-20260925/']:
        paths += [p+'result.md',p+'freeze.json',p+'review-independent-luna-low/review.md']
    paths += [CHAR+'result.md',CHAR+'freeze.json',
              CHAR+'review-independent-luna-low-20260925/review.md']
    paths += [str(p.relative_to(ROOT)) for p in HERE.glob('*-live-summary.txt')]
    for directory in ['hpc-algebra','hpc-generation']:
        d=ROOT/'research/coord-20260922'/directory
        for p in sorted(d.rglob('*')):
            if p.is_file() and '__pycache__' not in str(p):
                paths.append(str(p.relative_to(ROOT)))
    for p in dict.fromkeys(paths):
        if (ROOT/p).is_file():
            save('worktree', p, (ROOT/p).read_bytes())
    (HERE/'source-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')

def sources(manifest):
    bykey={(s['commit'],s['path']):s for s in manifest['sources']}
    def read(path, commit=None):
        s=bykey[(commit,path)]
        raw=(HERE/s['raw']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==s['sha256'],path
        return raw.decode()
    return read

def flatten_jobs(bank, read, commit):
    rows=[]
    for lane,path in bank.get('lanes',{}).items():
        q=yaml.safe_load(read(path,commit))
        for pack in q.get('packages',[]):
            for jid,j in pack.get('jobs',{}).items():
                info=j if isinstance(j,dict) else {'task':j}
                rows.append(dict(commit=commit,id=f"{lane}/{pack['id']}/{jid}",lane=lane,
                    package=pack['id'],consumer=pack.get('consumer',''),
                    state=info.get('state','open'),task=info.get('task',''),
                    next_test=info.get('next_test',''),source=path))
    return rows

def graph_relations(g):
    ns={n['id']:dict(id=n['id'],label=n['id'],kind='claim',status=n.get('status',''),
                    statement=n.get('statement',''),boundary=n.get('boundary','')) for n in g['nodes']}
    edges=[]
    def ensure(n):
        if n not in ns:ns[n]=dict(id=n,label=n,kind='external-reference',status='EXTERNAL')
    def edge(a,b,t):
        ensure(b);edges.append(dict(source=a,target=b,type=t))
    def expr(parent,e,path):
        if isinstance(e,str):edge(parent,e,'requires')
        elif isinstance(e,dict):
            if 'unknown' in e:
                name='GATE:'+hashlib.sha256(e['unknown'].encode()).hexdigest()[:10]
                ns[name]=dict(id=name,label=e['unknown'],kind='unknown-gate',status='UNKNOWN')
                edge(parent,name,'requires')
            else:
                for op,children in e.items():
                    name=f'{parent}::{op}:{path}'
                    ns[name]=dict(id=name,label=op.upper(),kind='operator',status=op.upper())
                    edge(parent,name,'requires')
                    for i,ch in enumerate(children):expr(name,ch,path+str(i))
    for n in g['nodes']:
        if n.get('requires'):expr(n['id'],n['requires'],'0')
        for ref in n.get('evidence_refs',[]):edge(n['id'],ref,'evidence')
    for rid,r in g.get('routes',{}).items():
        name='ROUTE:'+rid
        ns[name]=dict(id=name,label=rid,kind='route',status=r.get('logical_status',''),scope=r.get('scope',''))
        edge(r['goal'],name,'candidate')
        expr(name,r['requires'],'0')
    for e in g.get('research_links',[]):edge(e['from'],e['to'],'relevance')
    return list(ns.values()),edges

def history(manifest,read):
    records=[];qs=[];counts=[];changes=[];previous={};prevq={}
    for i,m in enumerate(manifest['commits']):
        c=m['commit'];g=yaml.safe_load(read('docs/proof-graph.yaml',c))
        nodes={n['id']:n for n in g['nodes']}
        q=flatten_jobs(yaml.safe_load(read('docs/lane-queue.yaml',c)),read,c)
        for n in nodes.values():records.append(dict(snapshot=i,commit=c,id=n['id'],status=n.get('status',''),
            requires=json.dumps(n.get('requires')),statement=n.get('statement',''),boundary=n.get('boundary','')))
        for n in sorted(set(previous)|set(nodes)):
            old=previous.get(n);new=nodes.get(n)
            if old!=new:changes.append(dict(snapshot=i,commit=c,id=n,
                event='added' if old is None else 'removed' if new is None else 'status' if old.get('status')!=new.get('status') else 'content',
                before=old.get('status','') if old else '',after=new.get('status','') if new else ''))
        cnt=collections.Counter(n.get('status','') for n in nodes.values())
        qc=collections.Counter(j['state'] for j in q)
        counts.append(dict(snapshot=i,commit=c,graph_records=len(nodes),queue_records=len(q),
            w16_records=sum(n.startswith('W16_') for n in nodes),
            w16_reviewed=sum(n.startswith('W16_') and 'PASS' in v.get('status','') for n,v in nodes.items()),
            graph_status_counts=dict(cnt),queue_state_counts=dict(qc),
            w16_queue_states=dict(collections.Counter(j['state'] for j in q if j['lane']=='W16'))))
        qs.extend(q);previous=nodes;prevq={j['id']:j for j in q}
    dump('history-counts.json',counts);table('node-history.csv',records);table('graph-changes.csv',changes)
    table('queue-history.csv',qs)
    g=yaml.safe_load(read('docs/proof-graph.yaml',manifest['base']))
    nodes,edges=graph_relations(g);dump('graph-nodes.json',nodes);table('graph-edges.csv',edges)
    dump('routes.json',g['routes']);dump('current-graph.json',g)

def runs(read):
    rows=[]
    for kind,path in [('saturated',MOD+'runs.json'),('unsaturated',NIL+'runs.json'),
        ('unsaturated',W16+'strict-delayed/exact-saturation-certificate/continuation-20260925/runs.json')]:
        obj=json.loads(read(path))
        for i,r in enumerate(obj.get('runs',[obj])):
            variables=r.get('variables')
            generators=r.get('generators')
            if path.startswith(NIL):variables,generators=[(59,239),(50,177)][i]
            if 'maple' in obj:pass
            if 'maple_version' in obj:variables,generators=50,177
            rows.append(dict(run=len(rows)+1,system=kind,variables=variables,generators=generators,
                engine='Maple' if 'maple_version' in obj else 'Singular',algorithm=r.get('algorithm',obj.get('algorithm')),
                cap_seconds=r.get('limit_seconds',r.get('intended_limit_seconds')),
                observed_seconds=r.get('observed_elapsed_seconds'),exit_status=r.get('exit_status'),
                termination=r.get('termination','timeout' if r.get('exit_status')==124 else ''),
                verdict=r.get('verdict'),source=path,record=i))
    table('cas-runs.csv',rows)
    reductions=[]
    specs={'saturated':[(76,297,'original + Rabinowitsch'),(60,240,'linear quotient'),(56,210,'nilpotent coordinates set to zero'),(53,180,'further linear quotient'),(51,178,'unit coefficients eliminated')],
           'unsaturated':[(75,296,'original source ideal'),(59,239,'linear quotient'),(50,177,'same nilpotent quotient; unit coefficients eliminated')]}
    for sys,seq in specs.items():
        for step,(v,g,label) in enumerate(seq):reductions.append(dict(system=sys,step=step,variables=v,generators=g,label=label,source=MOD+'result.md' if sys=='saturated' else NIL+'result.md'))
    table('cas-presentations.csv',reductions)

def clusters(manifest,read):
    import ast
    stats=[];families=[];indices=[];flags=[];chains=[];full=[];walks=[]
    for source in manifest['sources']:
        name=Path(source['path']).name
        if not name.endswith('-live-summary.txt'):continue
        content=read(source['path'])
        host=name.split('-')[0]
        for line in content.splitlines():
            if line.startswith('records '):
                m=re.match(r'records (\d+); status (.*)',line)
                counts=ast.literal_eval(m[2]);assert sum(counts.values())==int(m[1])
                for status,n in counts.items():stats.append(dict(snapshot=name,host=host,status=status,count=n,total=int(m[1]),source=source['path']))
            if '-ff-' in name:
                m=re.match(r'^(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$',line)
                if m:families.append(dict(snapshot=name,host=host,family=m[1],**dict(zip(['curves','cyclic','scanned','nonabelian_certified','index_ge_12','in_abstract_class'],map(int,m.groups()[1:])))))
                if 'scanned curves by max ' in line:
                    dist=ast.literal_eval(line[line.index('{'):]);kind='defect' if 'max D ' in line else 'complete_index'
                    for value,n in dist.items():indices.append(dict(snapshot=name,host=host,quantity=kind,value=value,count=n))
                if '!!! cid' in line:
                    m=re.search(r'cid (\d+) (\S+) \((\d+),(\d+)\) in_class=(\w+) (\{.*?\})',line)
                    f=ast.literal_eval(m[6]);flags.append(dict(host=host,cid=int(m[1]),family=m[2],n=int(m[3]),s=int(m[4]),in_class=m[5],**f,source=source['path']))
            if '-ch1-' in name and '!!! cid' in line:
                m=re.search(r'cid (\d+) (\S+) \((\d+),(\d+)\) nofold=(\w+) cleanA (\d+) cleanB (\d+) chambers (\d+)',line)
                walks.append(dict(cid=int(m[1]),family=m[2],n=int(m[3]),s=int(m[4]),nofold=m[5],cleanA=int(m[6]),cleanB=int(m[7]),chambers=int(m[8]),source=source['path']))
            m=re.match(r'^(\S+)\s+L=(\d+)\s+(\d+)->(\d+)\s+live (\d+)\.\.(\d+) resid<=(\d+) open=(\d+) jdone=(\d+) unresolved=(\d+) gbto=(\d+) ck=([\d.]+)MB cpu=(\d+)s',line)
            if m:
                fields=['layer','parents','children','live_min','live_max','residual_max','open','jdone','unresolved','gb_timeouts','checkpoint_mb','cpu_seconds']
                vals=[float(x) if '.' in x else int(x) for x in m.groups()[1:]]
                chains.append(dict(family=m[1],campaign='A' if m[1].startswith('cell') else 'B',**dict(zip(fields,vals)),source=source['path']))
            m=re.match(r'^g44_k(\d+)_p(\d+)\s+(\S+)\s+depth (\d+)/(\d+) nfree (\d+) resid (\d+)',line)
            if m:full.append(dict(k=int(m[1]),prime=int(m[2]),status=m[3],depth=int(m[4]),target_depth=int(m[5]),free=int(m[6]),residual=int(m[7]),source=source['path']))
    for name,data in [('cluster-status.csv',stats),('ff-families.csv',families),('ff-distributions.csv',indices),('ff-flags.csv',flags),('ch1-flags.csv',walks),('algebra-chains.csv',chains),('algebra-fullspace.csv',full)]:table(name,data)
    inventory=[{k:s[k] for k in ['path','bytes','sha256','local_mtime_utc']} for s in manifest['sources'] if '/hpc-' in s['path'] or s['path'].endswith('-live-summary.txt')]
    table('cluster-inventory.csv',inventory)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--capture',action='store_true');ap.add_argument('--base',default='HEAD');a=ap.parse_args()
    DATA.mkdir(parents=True,exist_ok=True)
    if a.capture:capture(a.base)
    manifest=json.loads((HERE/'source-manifest.json').read_text());read=sources(manifest)
    history(manifest,read);runs(read);clusters(manifest,read)
    dump('reviewed-worktree-overlay.json',dict(path=CHAR,scope='q>1 character-only obstruction retired; full system open',source='result.md and independent review, frozen separately from graph'))
    print(json.dumps(dict(base=manifest['base'],snapshots=len(manifest['commits']),frozen_sources=len(manifest['sources']))))

if __name__=='__main__':main()
