#!/usr/bin/env python3
"""Check provenance, arithmetic and scope counts; does not run a solver."""
import collections
import csv
import hashlib
import json
import platform
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
import PIL
from PIL import Image
import matplotlib
import networkx
import numpy
import sympy
import yaml
from equation_support import polynomial
from extract_data import HERE, NIL, sources

def csv_rows(name):
    return list(csv.DictReader((HERE/'data'/name).open()))

manifest=json.loads((HERE/'source-manifest.json').read_text())
keys=[]
for row in manifest['sources']:
    raw=(HERE/row['raw']).read_bytes()
    assert len(raw)==row['bytes']
    assert hashlib.sha256(raw).hexdigest()==row['sha256'],row['raw']
    keys.append((row['commit'],row['path']))
assert len(keys)==len(set(keys))
read=sources(manifest)
history=json.loads((HERE/'data/history-counts.json').read_text())
for snap in history:
    graph=yaml.safe_load(read('docs/proof-graph.yaml',snap['commit']))
    assert len(graph['nodes'])==snap['graph_records']
    assert collections.Counter(n['status'] for n in graph['nodes'])==snap['graph_status_counts']
    for name in ['W16_INTEGRALITY','W16_SCOPE_ASSEMBLY']:
        assert next(n['status'] for n in graph['nodes'] if n['id']==name)=='OPEN'
events=collections.Counter(r['event'] for r in csv_rows('graph-changes.csv') if int(r['snapshot'])>0)
edges=csv_rows('graph-edges.csv');edge_counts=collections.Counter(r['type'] for r in edges)
assert sorted((r['source'],r['target']) for r in edges if r['type']=='evidence')==sorted((n['id'],ref) for n in graph['nodes'] for ref in n.get('evidence_refs',[]))
assert sorted((r['source'],r['target']) for r in edges if r['type']=='candidate')==sorted((route['goal'],'ROUTE:'+key) for key,route in graph['routes'].items())
assert sorted((r['source'],r['target']) for r in edges if r['type']=='relevance')==sorted((r['from'],r['to']) for r in graph['research_links'])
def requirement_count(expression):
    if isinstance(expression,str) or 'unknown' in expression:return 1
    return sum(1+sum(requirement_count(c) for c in children) for children in expression.values())
assert edge_counts['requires']==sum(requirement_count(n['requires']) for n in graph['nodes'] if n.get('requires'))+sum(requirement_count(r['requires']) for r in graph['routes'].values())
cas=csv_rows('cas-runs.csv')
no_verdict={'none','no basis or power membership result','basis construction timed out; no membership or emptiness verdict'}
assert len(cas)==10 and all(r['verdict'] in no_verdict and r['cap_seconds']=='120' for r in cas)
assert [r['observed_seconds'] for r in cas if r['observed_seconds']]==['127']
counts=collections.Counter()
for row in csv_rows('cluster-status.csv'):
    counts[row['snapshot']]+=int(row['count'])
    assert int(row['total'])>=int(row['count'])
assert dict(counts)=={'acluster-ff-live-summary.txt':9369,'scluster-ff-live-summary.txt':9970,'scluster-ch1-live-summary.txt':1000}
flags=csv_rows('ff-flags.csv');assert len(flags)==2 and all(r['in_class']=='False' for r in flags)
walks=csv_rows('ch1-flags.csv');assert len(walks)==8 and all(int(r['cleanB'])==0 for r in walks)
assert sum(int(r['cleanA'])==0 for r in walks)==3
assert all(int(r['cleanA'])==0 or r['nofold']=='True' and int(r['cleanB'])==0 for r in walks)

# Second parser's independent coefficient check, using the plotting extractor.
raw=read(NIL+'unsaturated_radical_quotient.sing')
variables=re.search(r'ring R=0,\((.*?)\),dp;',raw)[1].split(',')
unit=json.loads(read(NIL+'inputs/modular-certificate-20260925/unit_elimination.json'))
gamma=polynomial(unit['gamma_expression'].replace('**','^'),variables)
kappa=polynomial(unit['kappa_expression'].replace('**','^'),variables)
index=variables.index('b0_0');exponent=[0]*50;exponent[index]=1
assert {e:c for e,c in gamma.items() if e[index]}=={tuple(exponent):Fraction(2)}
assert all(e[index]==0 for e in kappa)
child=subprocess.run([sys.executable,str(HERE/'clue-free-coordinate/check_exact.py')],capture_output=True,text=True,timeout=120,check=True)
(HERE/'data/clue-check-output.txt').write_text(child.stdout)

render=json.loads((HERE/'render-manifest.json').read_text());dimensions={}
assert len(render['outputs'])==16
for row in render['outputs']:
    path=HERE/row['path'];assert hashlib.sha256(path.read_bytes()).hexdigest()==row['sha256']
    with Image.open(path) as im:dimensions[row['path']]=list(im.size)
report=dict(source_files=len(keys),history_snapshots=len(history),graph_events_after_baseline=dict(events),graph_relation_counts=dict(edge_counts),
    source_parents_open_at_all_snapshots=True,cas_attempts_without_verdict=len(cas),
    collector_totals=dict(counts),ff_outside_class_flags=2,ch1_flags=8,ch1_cleanA_zero=3,
    exact_unit_coefficient=2,kappa_coordinate_independent=True,clue_checker_exit=child.returncode,
    rendered_dimensions=dimensions,versions=dict(python=platform.python_version(),matplotlib=matplotlib.__version__,
        numpy=numpy.__version__,sympy=sympy.__version__,networkx=networkx.__version__,pyyaml=yaml.__version__,pillow=PIL.__version__))
(HERE/'data/package-checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ['rendered_dimensions','versions']},indent=2))
