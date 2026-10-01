#!/usr/bin/env python3
"""Bounded exact algebra controls; not a source theorem or Keller certificate."""
import sympy as s
u, c, U, x, y = s.symbols('u c U x y')

def eq(a,b):
    assert s.simplify(s.expand(a-b)) == 0, (a,b)

def act(f, scale, cimage):
    return f.subs({u:scale*u,c:cimage}, simultaneous=True)

# Compare actual substitutions of both automorphisms, including a
# deliberately noncommuting control. No coefficient selection is a test oracle.
cases = [
    (2,2,-1,-1,{2:3,4:5}),
    (4,2,s.I,-1,{2:3,6:5}),
    (3,2,(-1+s.sqrt(3)*s.I)/2,-1,{1:2,2:3}),
]
noncommuting = 0
for q,e,zeta,eta,beta in cases:
    n=q+e
    bp=sum(b*u**(-j) for j,b in beta.items())
    source_x=u**(-q)
    source_y=u**n*(c-bp)
    deck_c=zeta**(-n)*c+sum(b*(zeta**(-j)-zeta**(-n))*u**(-j) for j,b in beta.items())
    eq(act(source_x,zeta,deck_c),source_x)
    eq(act(source_y,zeta,deck_c),source_y)
    hd=act(deck_c,eta,c)
    dh=act(c,zeta,deck_c)
    predicted=sum(b*(eta**(-j)-1)*(zeta**(-j)-zeta**(-n))*u**(-j) for j,b in beta.items())
    eq(hd-dh,predicted)
    if s.simplify(hd-dh)!=0:
        noncommuting+=1
    if all(j%2==0 for j in beta) and q%2==0 and e%2==0:
        eq(act(source_x,eta,c),source_x)
        eq(act(source_y,eta,c),source_y)
        source_x_bar=U**(-q//2)
        source_y_bar=U**(n//2)*(c-sum(b*U**(-j//2) for j,b in beta.items()))
        eq(source_x_bar.subs(U,u**2),source_x)
        eq(source_y_bar.subs(U,u**2),source_y)
assert noncommuting==1

# Independent chain-rule oracle on the full source-coordinate formulas, before and
# after lawful descent; this is not an admitted noninverse source.
q,e=4,2
beta=3/u**2+5/u**6
sx=u**(-q)
sy=u**(q+e)*(c-beta)
jac=s.det(s.Matrix([[s.diff(sx,u),s.diff(sx,c)],[s.diff(sy,u),s.diff(sy,c)]]))
eq(jac,-q*u**(e-1))
sxb=U**(-2)
syb=U**3*(c-3/U-5/U**3)
jbar=s.det(s.Matrix([[s.diff(sxb,U),s.diff(sxb,c)],[s.diff(syb,U),s.diff(syb,c)]]))
eq(jbar,-2)

# Negative source-preservation control: finite field symmetry on D(x)
# can have a pole on the retained line and no fixed point there.
# It illustrates why the common-pole normalizer step cannot be dropped.
phi_y=-y+1/x
eq(phi_y.subs({x:-x,y:phi_y},simultaneous=True), y-2/x)
# The actual order-two rational involution needs r(-x)=r(x).
phi_y=-y+1/x**2
eq(phi_y.subs({x:-x,y:phi_y},simultaneous=True),y)
assert s.denom(phi_y).has(x) or s.denom(s.together(phi_y)).has(x)
print('PASS: exact deck invariance, composition, noncommuting mutation, source-faithful quotient, and Jacobian chain rule.')
print('PASS: rational involution with a source-line pole is not a polynomial source automorphism.')
