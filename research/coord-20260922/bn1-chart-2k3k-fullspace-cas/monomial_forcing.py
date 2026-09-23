"""Cheap, always-valid simplification: repeatedly find any generator that
is a SINGLE MONOMIAL (one term, nonzero rational coefficient) in the
extra_constraints list; such c*v1^e1*...*vr^er=0 over a field forces at
least one factor v_i=0 -- when the monomial has a single variable this is
an unconditional, branch-free deduction v=0, which we substitute
everywhere and iterate. (Multi-variable monomials are left for the
downstream Groebner/manual step; we only use the safe single-variable
case here, so no case-split / branch-picking is introduced.)"""
import sympy as sp
from cascade_layers import run, c

def simplify(name, k, verbose=True):
    r = run(name, k, verbose=verbose)
    fp = list(r['free_params'])
    ec = [sp.expand(e) for e in r['extra_constraints']]
    ec = [e for e in ec if e != 0]
    forced_zero = []
    changed = True
    while changed:
        changed = False
        for e in list(ec):
            terms = sp.Add.make_args(e)
            if len(terms) == 1:
                t = terms[0]
                free = t.free_symbols & set(fp)
                if len(free) == 1:
                    v = free.pop()
                    forced_zero.append(v)
                    fp.remove(v)
                    ec = [sp.expand(x.subs(v,0)) for x in ec]
                    ec = [x for x in ec if x != 0]
                    changed = True
                    break
    return dict(name=name, k=k, forced_zero=forced_zero, remaining_free=fp,
                remaining_constraints=ec, r=r)

if __name__ == '__main__':
    import sys
    name, k = sys.argv[1], int(sys.argv[2])
    res = simplify(name, k)
    print("forced zero:", res['forced_zero'])
    print("remaining free params:", res['remaining_free'])
    print(f"remaining constraints: {len(res['remaining_constraints'])}")
    for e in res['remaining_constraints']:
        print(" ", e)
