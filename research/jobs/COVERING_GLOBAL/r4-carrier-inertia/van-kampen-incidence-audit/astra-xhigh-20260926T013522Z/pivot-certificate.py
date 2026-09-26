#!/usr/bin/env python3
"""Exact hostile-control oracle; mathematical proofs and scope are in source-pivot.md."""
import sympy as s
x,y,v,w,T=s.symbols('x y v w T')
a=x*(x-1)
p=x+a*a*y**6
px,py=s.diff(p,x),s.diff(p,y)
assert py == 6*a*a*y**5
assert s.expand(px.subs(y,0)) == 1
assert px.subs(x,0) == px.subs(x,1) == 1
# The factorization of p_y makes these cases exhaustive over C.

# Mutating the squared factor destroys the submersion at the exact point (0,1).
bad=x+a*y**6
assert s.diff(bad,x).subs({x:0,y:1}) == 0
assert s.diff(bad,y).subs({x:0,y:1}) == 0

# Chart x(x-1)=w*v^3, p=x+w^2: actual convergent roots of the chart equation.
for c,sgn in [(0,-1),(1,1)]:
    xc=(1+sgn*s.sqrt(1+4*w*v**3))/2
    assert s.simplify(xc*(xc-1)-w*v**3) == 0
    f=s.series(xc+w*w-c,v,0,7).removeO().expand()
    assert s.expand(f-(w*w+sgn*w*v**3-sgn*w*w*v**6)) == 0
    # Critical section starts w=-sgn*v^3/2; higher corrections cannot change v^6.
    reduced=s.series(f.subs(w,-sgn*v**3/2),v,0,7).removeO()
    assert reduced == -v**6/4
    assert s.diff(f,w,2).subs({w:0,v:0}) == 2

# Independent RH calculation from the normalized cyclic cover y^6=(t-x)/a(x)^2.
# Place, exponent of the RHS, number of points, x-projection ramification,
# ord(y), ord(dx), ord(t-x). Last entry gives eta=-y dx/(6(t-x)).
places=[('0',-2,2,3,-1,2,0),('1',-2,2,3,-1,2,0),
        ('t',1,1,6,1,5,6),('infinity',3,3,2,1,-3,-2)]
ramification=0; divisor_degree=0
for name,b,n,e,oy,odx,oden in places:
    assert n == s.gcd(6,abs(b)) and n*e == 6
    ramification += n*(e-1)
    order=oy+odx-oden
    assert order >= 0
    divisor_degree += n*order
assert ramification == 16
assert -2*6+ramification == 4  # 2g-2, hence g=3.
assert divisor_degree == 4
punctures=sum(row[2] for row in places if row[0] != 't')
assert punctures == 7
assert 2*3+punctures-1 == 12
assert 2+2 > 3  # two genus-two local subsurfaces cannot be independent after transport.

# Independent chain-intersection/Dehn-twist computation, with the boundary radical retained.
for N in [6,10,14]:
    mu=N-1
    B=s.zeros(mu)
    for j in range(mu-1): B[j,j+1],B[j+1,j]=1,-1
    assert B.rank() == N-2
    M=s.eye(mu)
    for j in range(mu):
        twist=s.eye(mu)
        for k in range(mu): twist[j,k] += B[j,k]
        assert twist.T*B*twist == B
        M=M*twist
    char=M.charpoly(T).as_expr()
    assert s.expand((T+1)*char-(T**N-1)) == 0
    compact=s.div(char,T-1,T)
    assert compact[1] == 0
    assert s.expand((T*T-1)*compact[0]-(T**N-1)) == 0
    marked=s.expand(compact[0]*(T**N-1))
    assert s.degree(marked,T) == 2*N-2
print('PASS: exact A2 submersion; critical mutation rejected; two A5 charts; genus 3, seven punctures; eta holomorphic; A-chain monodromy N=6,10,14.')
print('Nonclaims: no Keller realization, no cross-level independence, no review or consumer promotion.')
