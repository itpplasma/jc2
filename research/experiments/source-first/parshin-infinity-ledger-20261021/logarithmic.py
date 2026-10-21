#!/usr/bin/env python3
"""Source-marked logarithmic/principal-divisor column on the frozen SAME models."""
from pathlib import Path
import json
from itertools import combinations
import sympy as S

OWN=Path(__file__).resolve().parent
v=S.Symbol('v')
checks=[]

def check(name,condition):
    if not bool(condition):raise AssertionError(name)
    checks.append(name)

def raw_value(fd):
    if fd['type']=='dicritical':return S.Integer(0)
    if fd['value']=='infinity':return -S.Integer(fd['multiplicity'])
    if S.sympify(fd['value'])==0:return S.Integer(fd['multiplicity'])
    return S.Integer(0)

def degree(fd):
    num,den=S.fraction(S.cancel(S.sympify(fd['restriction'])))
    return max(S.degree(num,v),S.degree(den,v))

out=[]
for name in ['G0-sheared','polar-degree-eight','automorphism-2-2','triangular-5']:
    model=json.loads((OWN/f'{name}.json').read_text())
    rows={r['component']:r for r in model['components']}
    val={C:{'x':S.Integer(r['v_x']),'y':S.Integer(r['v_y']),
            'P':raw_value(r['P']),'Q':raw_value(r['Q'])} for C,r in rows.items()}
    neighbors={C:[] for C in rows}
    node_logs=[]
    for node in model['nodes']:
        A,B=node['components']
        neighbors[A].append(B);neighbors[B].append(A)
        for f in ['P','Q']:
            da,db=rows[A][f],rows[B][f]
            check('no common dicritical node in these controls',not (da['type']==db['type']=='dicritical'))
            for i,C,D in [(0,A,B),(1,B,A)]:
                fc=rows[C][f]
                if fc['type']=='invariant' and fc['value']!='infinity' and S.sympify(fc['value'])==0:
                    cs=S.sympify(node['indices'][f][i])
                    contact=-val[C][f]*cs-max(S.Integer(0),val[D][f])
                    check('no strict affine zero at boundary node',contact==0)
                if fc['type']=='dicritical':
                    check('dicritical restriction degree one',degree(fc)==1)
        entries={f'{f},{g}':str(val[A][f]*val[B][g]-val[A][g]*val[B][f]) for f,g in combinations(['x','y','P','Q'],2)}
        node_logs.append({'components':[A,B],'residue_along_first_component':entries,
                          'residue_along_second_component':{k:str(-S.sympify(a)) for k,a in entries.items()}})
    z={C:{} for C in rows}
    y_component='B2' if name in ['G0-sheared','polar-degree-eight'] else 'B1'
    for C,r in rows.items():
        # Independent source geometry: the strict x=0 line meets L at [0:1:0],
        # never blown here. The strict y=0 line meets the indicated component
        # at v=0, after its last center; both contacts are transverse.
        z[C]['x']=S.Integer(C=='L')
        z[C]['y']=S.Integer(C==y_component)
        for f in ['P','Q']:
            fd=r[f]
            if fd['type']=='dicritical':
                z[C][f]=degree(fd)-sum(max(S.Integer(0),val[D][f]) for D in neighbors[C])
            elif fd['value']!='infinity' and S.sympify(fd['value'])==0:
                # Independent local intersection orders, not C^2.
                local_sum=sum(S.sympify(a['index']) for a in r['extra_CS'].get(f,[]))
                for node in model['nodes']:
                    if C in node['components']:
                        i=node['components'].index(C)
                        local_sum+=S.sympify(node['indices'][f][i])
                z[C][f]=-val[C][f]*local_sum-sum(max(S.Integer(0),val[D][f]) for D in neighbors[C])
            else:z[C][f]=S.Integer(0)
            check('effective affine zero intersection',z[C][f]>=0)
        # Test the four principal-divisor identities with geometric zero contacts.
        for f in ['x','y','P','Q']:
            boundary=val[C][f]*S.Integer(r['self_intersection'])+sum(val[D][f] for D in neighbors[C])
            check(f'{name} {C} div {f} intersection',boundary+z[C][f]==0)
        # Boundary reciprocity includes intersections with affine zero divisors.
        for f,g in combinations(['x','y','P','Q'],2):
            boundary=sum(val[C][f]*val[D][g]-val[C][g]*val[D][f] for D in neighbors[C])
            affine=val[C][f]*z[C][g]-val[C][g]*z[C][f]
            check(f'{name} {C} log {f},{g} curve reciprocity',boundary+affine==0)
        if r['kind']=='E':
            check('mixed E disjoint strict x=0',z[C]['x']==0)
            check('E x self-intersection identity',val[C]['x']*S.Integer(r['self_intersection'])+sum(val[D]['x'] for D in neighbors[C])==0)
    check('boundary-only x equation deliberately rejected',val['L']['x']*S.Integer(rows['L']['self_intersection'])+sum(val[D]['x'] for D in neighbors['L'])!=0)
    check('boundary-only y equation deliberately rejected',val[y_component]['y']*S.Integer(rows[y_component]['self_intersection'])+sum(val[D]['y'] for D in neighbors[y_component])!=0)
    out.append({'name':name,'zero_divisor_intersections':z,'boundary_log_flags':node_logs,
                'scope':'all six source-marked pairs on boundary flags; aggregate affine-zero contributions included',
                'self_intersection_producer':'v_C(f) C^2+sum_neighbors v_D(f)+Z_f.C=0; neighbor valuations remain uncontrolled'})
(OWN/'logarithmic.json').write_text(json.dumps({'checks':len(checks),'models':out,'check_names':checks},indent=2,default=str)+'\n')
print('PASS',len(checks),'exact logarithmic/principal-divisor checks')
