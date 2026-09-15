#!/usr/bin/env python3
"""Exact obstructions to two extensions of the ten-generator method.

PREDICTIONS (fixed systems, not all-d assertions):
* In d=11, q_<6=0, q6 has exact nilpotence index 7.
* In d=13, q_<7=0, q7 has exact nilpotence index 8.
* In d=10, q1=q2=q3=q4=0, no K[q5,q6]-linear derivation
  has D(c)=b. The first two original residual rows already obstruct it.
Both leading roots and every later coordinate including c are retained.
Only exact characteristic-zero linear algebra is used; no Groebner basis.
The sibling core reconstructs every coefficient of the original square.
"""
from functools import lru_cache
from pathlib import Path
import argparse
import hashlib
import json
import time
import sympy as s
from check_r8_ten_generator_fifth_support import build

@lru_cache(None)
def mons(weights, total):
    if total < 0:
        return ()
    if not weights:
        return ((),) if total == 0 else ()
    return tuple((a,) + m for a in range(total // weights[0] + 1)
                 for m in mons(weights[1:], total-a*weights[0]))

class ExactQuotient:
    def __init__(self, d, root, low):
        self.d = d
        self.R, self.X, self.E, self.b, _ = build(d, root, low=tuple(low))
        self.K = self.R.domain
        self.W = tuple(low) + (d-3, d-2, d)

    def reduce(self, vec, piv, full=False):
        vec = dict(vec)
        out = {}
        while vec:
            k = min(vec)
            a = vec[k]
            if k not in piv:
                if full:
                    out[k] = vec.pop(k)
                    continue
                return vec
            for j, b in piv[k].items():
                z = vec.get(j, self.K.zero) - a*b
                if z:
                    vec[j] = z
                else:
                    vec.pop(j, None)
        return out

    @lru_cache(None)
    def component(self, total):
        mon = mons(self.W, total)
        pos = {m:i for i,m in enumerate(mon)}
        rows, labels, piv = [], [], {}
        for e in range(2*self.d, min(total, 4*self.d-4)+1):
            if not self.E[e]:
                continue
            for a in mons(self.W, total-e):
                vec = {pos[tuple(x+y for x,y in zip(a,m))]:v
                       for m,v in self.E[e].items()}
                rows.append(vec)
                labels.append((e,a))
                red = self.reduce(vec, piv)
                if red:
                    k = min(red)
                    piv[k] = {j:v/red[k] for j,v in red.items()}
        return mon, pos, rows, labels, piv

    def normal(self, f, total):
        _, pos, _, _, piv = self.component(total)
        return self.reduce({pos[m]:v for m,v in f.items()}, piv, full=True)

    def dual_witness(self, total, target):
        mon, pos, rows, labels, piv = self.component(total)
        reduced = self.normal(target,total)
        assert reduced, 'Target belongs; nonmembership prediction failed'
        free = min(reduced)
        functional = []
        for j in range(len(mon)):
            red = self.reduce({j:self.K.one}, piv, full=True)
            functional.append(red.get(free,self.K.zero))
        value = sum((v*functional[pos[m]] for m,v in target.items()),self.K.zero)
        assert value
        functional = [a/value for a in functional]
        assert all(sum((a*functional[j] for j,a in row.items()),self.K.zero)==self.K.zero
                   for row in rows)
        assert sum((v*functional[pos[m]] for m,v in target.items()),self.K.zero)==self.K.one
        return {'weight':total,'ambient_dimension':len(mon),'ideal_rank':len(piv),
                'monomials':mon,
                'dual':[(j,str(self.K.to_sympy(a))) for j,a in enumerate(functional) if a],
                'target_value':'1','all_original_macaulay_rows_annihilated':True}

    def exact_membership(self,total,target):
        mon, pos, rows, labels, _ = self.component(total)
        piv, tracks = {}, {}
        zero, one = self.K.zero, self.K.one
        def subtract(v, factor, other):
            for j,a in other.items():
                z=v.get(j,zero)-factor*a
                if z:v[j]=z
                else:v.pop(j,None)
        for j,row in enumerate(rows):
            red=dict(row); track={j:one}
            while red and min(red) in piv:
                k=min(red);a=red[k]
                subtract(red,a,piv[k]);subtract(track,a,tracks[k])
            if red:
                k=min(red);a=red[k]
                piv[k]={i:v/a for i,v in red.items()}
                tracks[k]={i:v/a for i,v in track.items()}
        rhs={pos[m]:v for m,v in target.items()};certificate={}
        while rhs and min(rhs) in piv:
            k=min(rhs);a=rhs[k]
            subtract(rhs,a,piv[k]);subtract(certificate,-a,tracks[k])
        assert not rhs, 'Membership prediction failed'
        reconstructed={}
        for j,a in certificate.items():
            subtract(reconstructed,-a,rows[j])
        assert reconstructed=={pos[m]:v for m,v in target.items()}
        return {'weight':total,'ambient_dimension':len(mon),'ideal_rank':len(piv),
                'cofactors':[(labels[j][0],labels[j][1],str(self.K.to_sympy(a)))
                            for j,a in sorted(certificate.items())],
                'exact_original_row_identity':True}

def nilpotence(d,r,n,root):
    A=ExactQuotient(d,root,range(r,d-3))
    lower=A.dual_witness((n-1)*r,A.X[0]**(n-1))
    upper=A.exact_membership(n*r,A.X[0]**n)
    print('PASS exact nilpotence',d,r,n,'root',root,
          'ranks',lower['ideal_rank'],upper['ideal_rank'],flush=True)
    return {'d':d,'r':r,'root':root,'exact_index':n,'nonmembership':lower,'membership':upper}

def derivation_obstruction(root):
    A=ExactQuotient(10,root,(5,6))
    K=A.K;u,v,c=A.X[-3:]
    um=[A.R.from_dict({m:K.one}) for m in mons(A.W,16)]
    vm=[A.R.from_dict({m:K.one}) for m in mons(A.W,17)]
    assert len(um)==len(vm)==3
    equations=[]; labels=[]
    for e in (20,21):
        columns=[A.normal(A.E[e].diff(u)*a,e+9) for a in um]
        columns += [A.normal(A.E[e].diff(v)*a,e+9) for a in vm]
        rhs=A.normal(-A.b*A.E[e].diff(c),e+9)
        for k in sorted(set(rhs).union(*(set(col) for col in columns))):
            equations.append([col.get(k,K.zero) for col in columns]+[rhs.get(k,K.zero)])
            labels.append((e,mons(A.W,e+9)[k]))
    piv={};tracks={};zero,one=K.zero,K.one
    for j,row in enumerate(equations):
        red=list(row);track=[zero]*len(equations);track[j]=one
        for k in sorted(piv):
            a=red[k]
            if a:
                red=[x-a*y for x,y in zip(red,piv[k])]
                track=[x-a*y for x,y in zip(track,tracks[k])]
        k=next((i for i,a in enumerate(red) if a),None)
        if k is not None:
            a=red[k];piv[k]=[x/a for x in red];tracks[k]=[x/a for x in track]
    assert 6 in piv
    lam=tracks[6]
    product=[sum((a*row[k] for a,row in zip(lam,equations)),zero) for k in range(7)]
    assert product==[zero]*6+[one]
    coeffpiv={}
    for row in equations:
        red=A.reduce({i:a for i,a in enumerate(row[:6]) if a},coeffpiv)
        if red:
            k=min(red);coeffpiv[k]={i:a/red[k] for i,a in red.items()}
    assert len(coeffpiv)==6 and len(piv)==7
    print('PASS no vertical D(c)=b at d10 two-low section, root',root,
          'coefficient/augmented ranks',6,7,flush=True)
    return {'d':10,'root':root,'low':(5,6),'source_derivative':'D(c)=b',
            'unknown_images_u':[str(f.as_expr()) for f in um],
            'unknown_images_v':[str(f.as_expr()) for f in vm],
            'equation_labels':labels,
            'coefficient_rank':6,'augmented_rank':7,
            'matrix':[[str(K.to_sympy(a)) for a in row] for row in equations],
            'left_certificate':[str(K.to_sympy(a)) for a in lam],
            'verified_left_product':[0]*6+[1]}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out')
    args=parser.parse_args();start=time.monotonic()
    powers=[nilpotence(d,r,n,root) for d,r,n in ((11,6,7),(13,7,8)) for root in (0,1)]
    derivations=[derivation_obstruction(root) for root in (0,1)]
    data={'status':'EXACT COMPUTATION; not a uniform origin-support theorem',
          'power_tests':powers,'derivation_obstructions':derivations}
    text=json.dumps(data,sort_keys=True,separators=(',',':'))
    print('PASS exact certificate SHA256',hashlib.sha256(text.encode()).hexdigest(),flush=True)
    if args.out:Path(args.out).write_text(json.dumps(data,indent=2)+'\n')
    print('PASS all checks; seconds',round(time.monotonic()-start,3),flush=True)
if __name__=='__main__':main()
