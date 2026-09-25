#!/usr/bin/env python3
"""Exact support extraction; never runs Singular, Maple, or a Groebner basis."""
import collections
import json
import re
from fractions import Fraction
import networkx as nx
import sympy as sp
from extract_data import HERE, DATA, NIL, sources, dump, table

def polynomial(text, variables):
    positions={v:i for i,v in enumerate(variables)}
    tokens=re.compile(r'\b([ab]\d+_\d+)(?:\^(\d+))?')
    result=collections.defaultdict(Fraction)
    for term in re.findall(r'[+-]?[^+-]+',text.replace(' ','')):
        exponent=[0]*len(variables)
        for m in tokens.finditer(term):exponent[positions[m[1]]]+=int(m[2] or 1)
        scalar=tokens.sub('1',term)
        assert re.fullmatch(r'[+\-]?[0-9*/]+',scalar),(term,scalar)
        pieces=re.split(r'([*/])',scalar)
        coefficient=Fraction(pieces[0])
        for op,value in zip(pieces[1::2],pieces[2::2]):
            coefficient=coefficient*int(value) if op=='*' else coefficient/int(value)
        result[tuple(exponent)]+=coefficient
    return {e:c for e,c in result.items() if c}

def multiply(a,b):
    out=collections.defaultdict(Fraction)
    for ea,ca in a.items():
        for eb,cb in b.items():out[tuple(x+y for x,y in zip(ea,eb))]+=ca*cb
    return {e:c for e,c in out.items() if c}

def main():
    m=json.loads((HERE/'source-manifest.json').read_text());read=sources(m)
    raw=read(NIL+'unsaturated_radical_quotient.sing')
    variables=re.search(r'ring R=0,\((.*?)\),dp;',raw)[1].split(',')
    body=re.search(r'ideal I=(.*?);',raw,re.S)[1]
    strings=[s.strip() for s in body.split(',')]
    assert len(variables)==50 and len(strings)==177
    polys=[polynomial(s,variables) for s in strings]
    syms=sp.symbols(' '.join(variables));loc=dict(zip(variables,syms))
    for i in [0,88,176]:
        p=sp.Poly(sp.sympify(strings[i].replace('^','**'),locals=loc),*syms,domain=sp.QQ)
        oracle={e:Fraction(int(c.p),int(c.q)) for e,c in p.terms()}
        assert oracle==polys[i],i
    unit=json.loads(read(NIL+'inputs/modular-certificate-20260925/unit_elimination.json'))
    target=json.loads(read(NIL+'radical_quotient.json'))
    gamma=polynomial(unit['gamma_expression'].replace('**','^'),variables)
    kappa=polynomial(unit['kappa_expression'].replace('**','^'),variables)
    product=polynomial(target['gamma_kappa_image'].replace('**','^'),variables)
    assert multiply(gamma,kappa)==product,'independent rational convolution of target'
    allp=polys+[gamma,kappa,product]
    rows=[];matrix=[];graph=nx.Graph();graph.add_nodes_from(variables)
    for i,p in enumerate(allp):
        exps=list(p)
        degrees=[max(e[j] for e in exps) if exps else 0 for j in range(len(variables))]
        support=[v for v,d in zip(variables,degrees) if d]
        name=str(i+1) if i<177 else ['gamma','kappa','F=gamma*kappa'][i-177]
        rows.append(dict(row=name,terms=len(p),total_degree=max(map(sum,exps)) if exps else 0,
            support_size=len(support),support=' '.join(support),max_denominator=max(c.denominator for c in p.values())))
        matrix.append(degrees)
        if i<177:
            for v in support[1:]:graph.add_edge(support[0],v)
    table('equation-rows.csv',rows)
    dump('equation-support.json',dict(variables=variables,rows=rows,maximum_exponents=matrix))
    summary=dict(variables=50,generators=177,target_terms=len(product),target_support=rows[-1]['support_size'],
        incidence_components=[sorted(c) for c in nx.connected_components(graph)],
        smallest_rows=sorted(rows[:177],key=lambda r:(r['support_size'],r['terms']))[:12],
        independent_oracles='SymPy QQ on rows 1,89,177; exact Fraction convolution gamma*kappa equals recorded F')
    dump('support-checks.json',summary)
    print(json.dumps({k:v for k,v in summary.items() if k not in ['smallest_rows','incidence_components']}))
    print('connected component sizes:',[len(c) for c in summary['incidence_components']])
    print('smallest row supports:',[(r['row'],r['support_size'],r['terms']) for r in summary['smallest_rows']])

if __name__=='__main__':main()
