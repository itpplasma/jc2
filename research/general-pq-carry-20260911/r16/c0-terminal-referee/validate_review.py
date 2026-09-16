#!/usr/bin/env python3
"""Worker-packet schema/reference check, deliberately not the repository gate."""
from pathlib import Path
import json
import yaml
root=Path(__file__).resolve().parent
data=yaml.safe_load((root/'live-proof-dag.yaml').read_text())
labels=set(data['metadata']['labels'])
nodes=data['nodes']
assert data['metadata']['terminal_verdict']=='OPEN'
assert not data['metadata']['terminal_success']
assert len(data['compositions'])==6
for key,node in nodes.items():
    assert node['label'] in labels,(key,node)
    assert isinstance(node['label'],str)
refs={'requires','produces','supporting','consumer','target','candidate_producer'}
def walk(value,key=''):
    if key in refs:
        for ref in value if isinstance(value,list) else [value]:
            assert ref in nodes,(key,ref)
    elif key=='candidate_producers_for_JD':
        for group in value:
            for ref in group:
                assert ref in nodes,ref
    elif isinstance(value,dict):
        for k,v in value.items(): walk(v,k)
    elif isinstance(value,list):
        for v in value: walk(v)
walk(data['consumers']);walk(data['compositions'])
for comp in data['compositions'].values():
    assert comp['label']=='OPEN'
assert nodes['JC2']['label']==nodes['JC2_COUNTEREXAMPLE']['label']=='OPEN'
edges=set()
for consumer in data['consumers'].values():
    edges.update((x,consumer['produces']) for x in consumer.get('requires',[]))
for comp in data['compositions'].values():
    for route in comp.get('alternative_routes',[comp]):
        if 'target' in route:
            edges.update((x,route['target']) for x in route.get('requires',[]))
    for group in comp.get('candidate_producers_for_JD',[]):
        edges.update((x,'U4_JD') for x in group)
adj={x:set() for x in nodes}
for a,b in edges: adj[a].add(b)
visiting=set();visited=set()
def visit(v):
    assert v not in visiting,('cycle',v)
    if v in visited: return
    visiting.add(v)
    for w in adj[v]: visit(w)
    visiting.remove(v);visited.add(v)
for v in nodes: visit(v)
print(json.dumps({'status':'PASS','acyclic':True,'edges':len(edges),'nodes':len(nodes),'compositions':6,
 'scope':'Worker schema and reference checks only; no mathematical or repository-wide gate.',
 'terminal_verdict':'OPEN'},indent=2))
