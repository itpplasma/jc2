#!/usr/bin/env python3
"""Supplemental exact identities for nonmonic survivor note; not an independent proof review."""
from __future__ import annotations
import json
import platform
import sympy as s


def main() -> None:
    x, y, z, w = s.symbols('x y z w')
    H = y**2-x**3-2*x
    K = x*H-1
    L, U, V, W = x*K**2, y*K**3, y*H*K, y*H**2
    relations = [
        H*L-K**2*(1+K), H*U-K**2*V, H*V-K*W,
        V*L-(1+K)*U,
        W**2-H*((1+K)**3+2*(1+K)*H**2+H**4),
        W*V-K*((1+K)**3+2*(1+K)*H**2+H**4),
        V**2-(1+K)**2*L-H**3*K**2-2*(1+K)*H*K**2,
    ]
    for relation in relations:
        assert s.expand(relation) == 0
    assert s.expand(s.diff(H,x)*s.diff(K,y)-s.diff(H,y)*s.diff(K,x)+2*y*H) == 0
    assert s.rem(L-x,H,y) == 0
    assert s.rem(U+y,H,y) == 0

    def initial(poly: s.Expr) -> tuple[int, s.Expr]:
        terms = s.expand(poly).as_ordered_terms()
        order = min(int(t.as_powers_dict().get(z,0)) for t in terms)
        coefficient = s.expand(sum(t/z**order for t in terms
                                  if t.as_powers_dict().get(z,0) == order))
        return order, coefficient

    checks = []
    for h in range(1,7):
        xx, yy = z**-2, z**-3+z+z**(h+5)*w
        mapping = {x:xx,y:yy}
        hh = s.expand(H.subs(mapping, simultaneous=True))
        kk = s.expand(K.subs(mapping, simultaneous=True))
        ww = s.expand(W.subs(mapping, simultaneous=True))
        assert initial(hh) == (2,s.Integer(1))
        assert initial(kk) == (h,2*w)
        assert initial(ww) == (1,s.Integer(1))
        residue_generator = (V if h==1 else
                             x**(h//2)*K if h%2==0 else
                             x**((h-3)//2)*y*K)
        assert initial(residue_generator.subs(mapping, simultaneous=True)) == (0,2*w)
        jac = s.diff(xx,z)*s.diff(yy,w)-s.diff(xx,w)*s.diff(yy,z)
        assert s.expand(jac+2*z**(h+2)) == 0
        checks.append({'h':h,'e':h+3,'H_value':2,'K_value':h,
                       'degree_one_initial':'z','residue_initial':'2*w'})
    print(json.dumps({'status':'PASS','python':platform.python_version(),
                      'sympy':s.__version__,'exact_relations':7,
                      'jacobian_and_two_curve_restrictions':True,
                      'parameter_sanity_checks':checks,
                      'scope':'Supplemental finite replay; all-degree and all-h claims use the written proof.'},indent=2))


if __name__ == '__main__':
    main()
