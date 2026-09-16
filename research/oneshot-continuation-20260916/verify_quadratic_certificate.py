#!/usr/bin/env python3
"""Check the universal quadratic-separator no-go certificate over Q.

Uses only Python's standard library. No numerical tolerance, support extrapolation,
external theorem, or symbolic algebra system is used by this verifier.
"""
from __future__ import annotations
import json
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from functools import lru_cache

Poly = dict[tuple[int, int, int], Q]

def add_to(out: dict, key, value: Q) -> None:
    value += out.get(key, Q(0))
    if value:
        out[key] = value
    else:
        out.pop(key, None)

@lru_cache(None)
def reduce_monomial(a: int, b: int, c: int) -> tuple:
    if c <= 1:
        return (((a, b, c), Q(1)),)
    out: Poly = {}
    # w^c = w^(c-1) + q^2 r w^(c-2).
    for args in ((a, b, c-1), (a+2, b+1, c-2)):
        for m, v in reduce_monomial(*args):
            add_to(out, m, v)
    return tuple(out.items())

def bracket_monomials(f: tuple, g: tuple) -> Poly:
    out: Poly = {}
    # In variable order (q,r,w): {q,r}=2w-1, {q,w}=q^2,
    # {r,w}=-2qr.
    poisson = {(0,1): [((0,0,1),2),((0,0,0),-1)],
               (0,2): [((2,0,0),1)],
               (1,2): [((1,1,0),-2)]}
    for (i,j), entries in poisson.items():
        c = f[i]*g[j]-f[j]*g[i]
        if not c:
            continue
        base = [f[k]+g[k] for k in range(3)]
        base[i] -= 1
        base[j] -= 1
        for shift, scalar in entries:
            args = tuple(base[k]+shift[k] for k in range(3))
            assert min(args) >= 0
            for mon, val in reduce_monomial(*args):
                add_to(out, mon, Q(c*scalar)*val)
    return out

def exterior_product(a: dict, b: dict) -> dict:
    out = {}
    for ia, va in a.items():
        for ib, vb in b.items():
            seq = ia+ib
            if len(set(seq)) != len(seq):
                continue
            inversions = sum(seq[i] > seq[j]
                             for i in range(len(seq)) for j in range(i+1,len(seq)))
            add_to(out, tuple(sorted(seq)), va*vb*(-1)**inversions)
    return out

def main() -> None:
    path = Path(__file__).with_name('quadratic_certificate.json')
    data = json.loads(path.read_text())
    monomials = [tuple(m) for m in data['monomials']]
    assert len(set(monomials)) == len(monomials)
    assert all(a >= 0 and b >= 0 and c in (0,1) and (a,b,c)!=(0,0,0)
               for a,b,c in monomials)
    pairs = list(combinations(range(len(monomials)),2))
    def decode(obj: dict) -> dict:
        return {pairs[int(i)]: Q(v) for i,v in obj.items() if Q(v)}
    xi = decode(data['xi'])
    # Verify the distinguished tensor against its literal stated formula,
    # independently of its serialized two-vector coefficients.
    def atom(m: tuple) -> dict:
        return {(monomials.index(m),): Q(1)}
    qv, rv, wv = atom((1,0,0)), atom((0,1,0)), atom((0,0,1))
    wrv, qrv = atom((0,1,1)), atom((1,1,0))
    expected = {}
    for coef, left, right in ((2,qv,wrv),(-1,qv,rv),(-6,wv,qrv)):
        for key,value in exterior_product(left,right).items():
            add_to(expected,key,Q(coef)*value)
    assert xi == expected, 'serialized xi is not the stated xi0'
    kernels = {int(i): decode(v) for i,v in data['kernels'].items()}
    def beta(vec: dict) -> Poly:
        out: Poly = {}
        for (i,j),a in vec.items():
            for mon,b in bracket_monomials(monomials[i],monomials[j]).items():
                add_to(out,mon,a*b)
        return out
    assert beta(xi) == {(0,0,0):Q(1)}, 'beta(xi0) != 1'
    for i,vec in kernels.items():
        assert not beta(vec), f'K_{i} is not in ker beta'
    rhs = {}
    for label,coef in data['terms']:
        c = Q(coef)
        if label[0]=='x':
            prod = exterior_product(xi,kernels[label[1]])
        elif label[0]=='k':
            prod = exterior_product(kernels[label[1]],kernels[label[2]])
        else:
            raise ValueError('unknown certificate label')
        for key,val in prod.items():
            add_to(rhs,key,c*val)
    lhs = exterior_product(xi,xi)
    assert lhs and lhs == rhs, 'full exterior-four identity failed'
    report={'field':'Q','basis_dimension':len(monomials),
            'kernel_vectors_checked':len(kernels),'identity_terms':len(data['terms']),
            'beta_xi0':1,'all_beta_K_zero':True,'full_exterior_identity':True}
    print(json.dumps(report,indent=2))
    Path(__file__).with_name('quadratic_verification.json').write_text(json.dumps(report,indent=2)+'\n')

if __name__=='__main__':
    main()
