"""Sparse polynomial substitution for the large (2,7) coefficient identities.

Pure polynomial arithmetic: substitute the stored parametrization into a stored
expanded polynomial and read off one coefficient of `coeff_var`.
"""
import sympy as S
from sympy.polys.rings import ring


def sparse_coeff(expr, subs_map, coeff_var, power, gens):
    gens = list(gens)
    CR, *cg = ring(' '.join(gens), S.QQ)
    pmap = dict(zip(gens, cg))
    RR, X = ring(str(coeff_var), CR)
    cvs = S.Symbol(str(coeff_var))
    gsyms = [S.Symbol(g) for g in gens]

    def lift(co):
        return RR.ground_new(CR.domain.convert(S.Rational(co)))

    def to_sparse(p):
        pol = S.Poly(S.expand(p), cvs, *gsyms)
        out = RR.zero
        for mon, co in pol.terms():
            t = lift(co) * X**mon[0]
            for gi, e in zip(gens, mon[1:]):
                if e:
                    t = t * RR.ground_new(pmap[gi]**e)
            out = out + t
        return out

    keys = [k for k in subs_map if str(k) not in gens and str(k) != str(cvs)]
    values = {k: to_sparse(subs_map[k]) for k in keys}
    pows = {k: [RR.one] for k in keys}
    nk = len(keys)
    pol = S.Poly(S.expand(expr), *keys, cvs, *gsyms)
    total = RR.zero
    for mon, co in pol.terms():
        t = lift(co) * X**mon[nk]
        for k, e in zip(keys, mon[:nk]):
            while len(pows[k]) <= e:
                pows[k].append(pows[k][-1] * values[k])
            t = t * pows[k][e]
        for gi, e in zip(gens, mon[nk + 1:]):
            if e:
                t = t * RR.ground_new(pmap[gi]**e)
        total = total + t
    val = total.to_dict().get((power,), CR.zero)
    return val.as_expr() if hasattr(val, 'as_expr') else S.sympify(val)
