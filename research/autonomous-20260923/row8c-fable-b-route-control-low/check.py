"""Exact localized-fibre oracle; no topology or covering characterization encoded."""
import json
import sympy as s
u,w=s.symbols('u w')
rows=[]
for e in (1,3):
    zero=s.groebner([u**e,u*w-1],w,u)
    one=s.groebner([u**e-1,u*w-1],w,u)
    assert list(zero)==[1]
    eliminant=[p.as_expr() for p in one.polys if not p.as_expr().has(w)]
    assert len(eliminant)==1
    h=s.Poly(eliminant[0],u)
    assert h.degree()==e and s.gcd(h,h.diff()).degree()==0
    rows.append(dict(e=e,zero_basis=[str(p) for p in zero],
                     one_basis=[str(p) for p in one],
                     one_fibre_length=h.degree(),one_fibre_reduced=True))
print(json.dumps(dict(field='QQ (hence C by extension)',variables=['w','u'],
                     localization='u inverted via uw-1',results=rows),indent=2))
