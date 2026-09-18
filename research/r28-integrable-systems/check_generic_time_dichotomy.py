#!/usr/bin/env python3
"""Exact scoped checks for packet 03: canonical generic time and a no-time submersion."""
import json
import sympy as s

x,y,z,c=s.symbols('x y z c')
checks=0

def zero(expr):
    global checks
    assert s.cancel(expr)==0, s.factor(expr)
    checks += 1

def jac(P,Q):
    return s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)

# Hostile control from packet 03.
P=x+x**2*y**2
Px=s.diff(P,x)
Py=s.diff(P,y)
Z=x*y

# Exact gradient and nonsingularity certificate: Groebner ideal <Px,Py> is unit.
zero(Px-(1+2*x*y**2))
zero(Py-2*x**2*y)
G=s.groebner([Px,Py],x,y,order='lex')
assert list(G)==[s.Integer(1)], G
checks += 1

# Hamiltonian derivation and generic-fibre coordinate.
zero(jac(P,Z)-x)
zero(P-(x+Z**2))

# On P=c: x=c-z^2, hence delta z=c-z^2 and eta=dz/(c-z^2).
delta_z=s.expand(jac(P,Z).subs({x:c-z**2, y:z/(c-z**2)}))
zero(delta_z-(c-z**2))
eta=s.cancel(1/(c-z**2))
zero(eta*delta_z-1)

# Exact rational differentials have zero local residue. eta has two nonzero residues
# after adjoining sqrt(c), so there is no rational Hamiltonian time.
rp=s.residue(eta,z,s.sqrt(c))
rm=s.residue(eta,z,-s.sqrt(c))
zero(rp+s.Rational(1,2)/s.sqrt(c))
zero(rm-s.Rational(1,2)/s.sqrt(c))
zero(rp+rm)
assert rp != 0 and rm != 0
checks += 1

# Coordinate positive control P=x: delta=d/dy and eta=dy=d(y).
P0=x
Q0=y
zero(jac(P0,Q0)-1)
zero(s.diff(Q0,y)-1)

print(json.dumps({
    'status':'PASS',
    'assertions':checks,
    'control_P':'x + x^2*y^2',
    'generic_coordinate':'z=x*y',
    'generic_derivation':'delta(z)=c-z^2',
    'eta':'dz/(c-z^2)',
    'residues':[str(rp),str(rm)],
    'conclusion':'P is a polynomial submersion but eta is not rationally exact; no rational time exists',
    'scope':'exact control and coordinate identities; universal two-stage equivalence is proved in packet 03'
},indent=2))
