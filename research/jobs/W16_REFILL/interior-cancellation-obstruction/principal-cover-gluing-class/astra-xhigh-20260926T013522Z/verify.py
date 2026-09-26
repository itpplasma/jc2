#!/usr/bin/env python3
"""Exact independent controls for the point defect; not a Keller search."""
import json
import sympy as sp

u, c = sp.symbols('u c')
a, b, d = sp.symbols('a b d')

def jac(f, h):
    return sp.expand(sp.diff(f,u)*sp.diff(h,c)-sp.diff(f,c)*sp.diff(h,u))

F = c**4+4*u*c
G = c**6+6*u*c**3+6*u**2
assert sp.expand(F.subs({u:-u,c:-c}, simultaneous=True)-F) == 0
assert sp.expand(G.subs({u:-u,c:-c}, simultaneous=True)-G) == 0
assert jac(F,G) == -48*u**2
assert sp.expand(G.subs(u,-c**3/4)) == -c**6/8
assert sp.expand(G.subs(c,0)) == 6*u**2

# Independent invariant normal form: u^i*c^j -> a^floor(i/2)*d^floor(j/2)
# times b when i,j are odd. Every bracket must be invariant.
def descend(f):
    out = 0
    for (i,j), coef in sp.Poly(f,u,c,domain=sp.QQ).terms():
        assert (i+j)%2 == 0
        out += coef*a**(i//2)*d**(j//2)*b**(i%2)
    assert sp.expand(out.subs({a:u**2,b:u*c,d:c**2})-f) == 0
    return sp.expand(out)

brackets = [descend(jac(h,k)) for h in [u**2,u*c,c**2] for k in [F,G]]
I = sp.groebner([a*d-b**2]+brackets,a,b,d,order='lex',domain=sp.QQ)
assert [p.as_expr() for p in I.polys] == [a,b,d]
assert I.reduce(sp.Integer(1))[1] == 1  # the missing canonical generator
assert all(I.reduce(v)[1] == 0 for v in [a,b,d])

# Mutation oracle: replacing the full image ideal with its divisorial hull
# would predict the unit ideal, hence zero defect. The surviving 1 catches it.
mutated = sp.groebner([sp.Integer(1)],a,b,d,domain=sp.QQ)
assert mutated.reduce(sp.Integer(1))[1] == 0

# Smooth ramified control: the point defect can vanish despite order-2 different.
Fs, Gs = u**3, c
assert jac(Fs,Gs) == 3*u**2
smooth_image = sp.groebner([jac(h,k) for h in [u,c] for k in [Fs,Gs]],u,c,domain=sp.QQ)
assert smooth_image.reduce(sp.Integer(1))[1] == 0

out = {
    'field':'QQ',
    'finite_quotient_control': {
        'g':2,'e':3,'jacobian':str(jac(F,G)),
        'invariant_brackets':[str(f) for f in brackets],
        'image_ideal_groebner':[str(p.as_expr()) for p in I.polys],
        'defect_length':1,
        'interior_hilbert_basis':[[1,1]],
        'bound_is_sharp':True,
        'isolated_zero_proof':'F=c(c^3+4u); restrictions of G are 6u^2 and -c^6/8'
    },
    'smooth_ramified_control':{'jacobian':str(jac(Fs,Gs)),'defect_length':0},
    'divisorial_hull_mutation_rejected':True,
    'scope':'Exact controls only; universal bound is proved in result.md; no actual Keller realization.'
}
print(json.dumps(out,indent=2))
