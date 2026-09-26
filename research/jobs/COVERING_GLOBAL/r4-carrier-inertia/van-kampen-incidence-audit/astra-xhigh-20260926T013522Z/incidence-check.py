"""Exact curve-level controls; these are not Keller-source realizations."""
import json
import sympy as s
z,x=s.symbols('z x')
U=z**4+z
out=[]
for name,V,degree,cusp_order in [
    ('cusp_through',z**6,9,3),
    ('cusp_avoiding',z**6+1,9,0),
    ('different_leading_ratio',2*z**6,12,3),
]:
    # Generic-fibre gcd, independently of degree arithmetic, proves birationality.
    g=s.gcd(s.Poly(U.subs(z,x)-U,x,domain=s.QQ.frac_field(z)),
            s.Poly(V.subs(z,x)-V,x,domain=s.QQ.frac_field(z))).monic()
    assert g.as_expr()==x-z
    assert s.gcd(s.diff(U,z),s.diff(V,z))==1
    R=s.expand(V**2-U**3)
    assert s.degree(R,z)==degree
    order=min(k[0] for k,c in s.Poly(R,z).terms())
    assert order==cusp_order
    cusp_gcd=s.gcd(U,V)
    if name=='cusp_avoiding': assert cusp_gcd==1
    else: assert cusp_gcd==z
    out.append(dict(name=name,U=str(U),V=str(V),R=str(s.factor(R)),
        immersion=True,birational=True,affine_intersection=degree,
        infinity_intersection=18-degree,cusp_intersection=cusp_order))
# Mutation outside the normalization-degree contract: an actual twofold parameter.
U0,V0=z**4,z**6
assert s.gcd(s.Poly(U0.subs(z,x)-U0,x,domain=s.QQ.frac_field(z)),
             s.Poly(V0.subs(z,x)-V0,x,domain=s.QQ.frac_field(z))).monic().as_expr()==x**2-z**2
assert s.gcd(s.diff(U0,z),s.diff(V0,z))!=1
print(json.dumps({'status':'PASS','field':'Q, hence C','controls':out,
 'mutation':'(z^4,z^6) rejected: nonbirational and nonimmersed',
 'scope':'Only polynomial normalization curves on the (2,3) degree ray; no source or cover'},indent=2))
