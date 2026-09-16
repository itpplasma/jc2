#!/usr/bin/env python3
"""Expand sealed exact coefficients and deterministically rebuild all raw systems.
No search and no Groebner basis computation occurs here. Stored affine wedge
solutions are checked before regenerating ALL their Pluecker equations.
"""
import argparse,base64,hashlib,json,zlib
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from poisson import *
from fixed_scan import MENU,SUPPORTS
from support_census import shapes
ROOT=Path(__file__).resolve().parents[1]
EXPECTED='8f5d1b7ce4161090bcc63cca9fd9a7f824bdb286fbdd4aa786d4fe3dffa0d321'
def write(root,name,value):
    p=root/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(value,sort_keys=True,indent=2)+'\n')
def unpack(root):
    parts=sorted((ROOT/'results/evidence').glob('*.b64'))
    assert len(parts)==5,'Expected five evidence parts'
    payload=base64.b64decode(''.join(p.read_text() for p in parts))
    assert hashlib.sha256(payload).hexdigest()==EXPECTED,'Evidence digest mismatch'
    E=json.loads(zlib.decompress(payload));runs=[];groups=defaultdict(list);count=0
    for n in (2,4,6,8):
        for polynomial in MENU:
            F=parse(polynomial,n)
            for name,S in SUPPORTS:
                vector=E['fixed_F_duals']['duals'][E['fixed_F_duals']['map'][len(runs)]]
                dual={tuple(v[:3]):s.Rational(v[3]) for v in vector}
                cols=[bracket(F,mono(*m),n) for m in S]
                rows=sorted(set([(0,0,0)]).union(*(set(c) for c in cols)))
                assert dual.get((0,0,0))==1
                for column in cols:
                    assert sum(c*dual.get(m,0) for m,c in column.items())==0;count+=1
                record={'n':n,'F':terms(F),'G_support':[list(m) for m in S],
                        'rows':len(rows),'columns':len(S)}
                record['input_sha256']=digest(record)
                record.update(status='EXACT_DUAL',dual=vector,dual_sha256=digest(vector),
                              F_name=str(polynomial),support_name=name)
                groups[record['dual_sha256']].append(len(runs));runs.append(record)
    write(root,'results/fixed-F-duals.json',{'summary':{'runs':len(runs),'identical_dual_clusters':len(groups),
          'scope':'Named F and G supports only'},'runs':runs})
    write(root,'results/dual-patterns.json',[{'dual_sha256':k,'run_indices':v,'count':len(v),'dual':runs[v[0]]['dual']} for k,v in sorted(groups.items())])
    supports=dict(shapes());supports['triangle2']=support_triangle(2);systems=0
    for filename,old in E['systems'].items():
        D=old.copy();n=D['n'];S=supports[D['shape']];S0=[m for m in S if m!=(0,0,0)]
        variables,raw,_,_,H=system(S,n)
        inp={'n':n,'support':[list(m) for m in S],'variables':[str(v) for v in variables],
             'equations':[[*m,str(c)] for m,c in sorted(H.items())]}
        assert digest(inp)==D['input_sha256'];D['input']=inp
        pairs=list(combinations(range(len(S0)),2))
        if 'dual' in D:
            dual={tuple(v[:3]):s.Rational(v[3]) for v in D['dual']};assert dual.get((0,0,0))==1
            for i,j in pairs:
                B=bracket(mono(*S0[i]),mono(*S0[j]),n)
                assert sum(c*dual.get(m,0) for m,c in B.items())==0
        else:
            solution=tuple(s.sympify(v) for v in D['rational_wedge_solution'])
            assert len(solution)==len(pairs)
            check=scale(mono(),-1)
            for a,(i,j) in zip(solution,pairs):
                check=add(check,scale(bracket(mono(*S0[i]),mono(*S0[j]),n),a))
            assert not check
            P=dict(zip(pairs,solution));plucker=[]
            for i,j,k,l in combinations(range(len(S0)),4):
                v=s.expand(P[i,j]*P[k,l]-P[i,k]*P[j,l]+P[i,l]*P[j,k])
                if v and v not in plucker:plucker.append(v)
            free=sorted(set().union(*(v.free_symbols for v in plucker)),key=str)
            assert [str(v) for v in free]==D['plucker_variables']
            D['plucker_equations']=[str(v) for v in plucker]
        write(root,'systems/'+filename,D);systems+=1
        text='// Generated, not executed in Singular in this environment.\n'
        text+='// input SHA256 '+D['input_sha256']+'\nring R=0,('+(','.join(map(str,variables)) or 'dummy')+'),dp;\nideal I=\n'
        text+=',\n'.join(str(v).replace('**','^') for v in raw)+';\nideal G=std(I);\nG;\n'
        (root/'systems'/filename.replace('.json','.sing')).write_text(text)
    outputs={'census':'support-census','independent_verification':'independent-verification',
             'native_replay':'replay','upstream_replay':'upstream-replay','recurrences':'recurrences',
             'mixed-duals':'mixed-duals','environment':'environment','reconstructed-candidates':'reconstructed-candidates'}
    for key,name in outputs.items():write(root,'results/'+name+'.json',E[key])
    result={'status':'PASS','fixed_F_runs':len(runs),'dual_column_checks':count,
            'dual_clusters':len(groups),'literal_systems':systems,'evidence_sha256':EXPECTED}
    write(root,'results/unpack-verification.json',result);return result
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT)
    args=parser.parse_args();print(json.dumps(unpack(args.output),indent=2))
