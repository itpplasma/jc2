#!/usr/bin/env python3
"""Exact identities/controls, not an all-degree automorphism classifier."""
import json
import signal
import time
import sympy as s

signal.alarm(120)
started = time.monotonic()
q, w, r, x, y, z = s.symbols("q w r x y z")
lam, v, a, b = s.symbols("lambda v a b", nonzero=True)
c0, c1, c2, e0, e1, e2, e3 = s.symbols("c0 c1 c2 e0 e1 e2 e3")
T, A = w*(w-1), w-v
B, C, E = a*w+b, c2*w*w+c1*w+c0, e3*w**3+e2*w*w+e1*w+e0
H = lam*w**3*(w-1)
rows = {-2: H, 0: E, 1: A*C, 2: A*A*B, 3: A**3}
F = sum(q**i*f for i, f in rows.items())
Fnative = lam*r*w*w + sum(q**i*rows[i] for i in range(4))
checks = []


def zero(name, expression):
    assert s.expand(expression) == 0, name
    checks.append(name)


def nonzero(name, expression):
    assert s.expand(expression) != 0, name
    checks.append(name)


def normal(expr):
    return s.rem(expr, w*w-w-q*q*r, w)


u = [[e0,e1,e2,e3], [-v*c0,c0-v*c1,c1-v*c2,c2],
     [b*v*v,a*v*v-2*b*v,b-2*a*v,a], [-v**3,3*v*v,-3*v,1]]
F0 = lam*q*q*r*r + sum(q**i*(p[0]+q*q*r*(p[2]+p[3])) for i,p in enumerate(u))
F1 = lam*r + sum(q**i*(p[1]+p[2]+p[3]+q*q*r*p[3]) for i,p in enumerate(u))
zero("native normal form, independent monic remainder", normal(Fnative)-F0-w*F1)
zero("native Laurent realization", Fnative.subs(r,T/q**2)-F)
zero("negative row has both endpoint factors", s.rem(H,T,w))
nonzero("mutated negative row fails native endpoint test", s.rem(H+1,T,w))

D, R = 1+x*x*y, 2*y+x*x*y*y
phi = (x*D,D*D,R)
J = lambda f,g: s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
zero("decoder relation", phi[0]**2*phi[2]-phi[1]*(phi[1]-1))
zero("decoder q,w Jacobian", J(phi[0],phi[1])-2*phi[0]**2)
zero("decoder q,r Jacobian", J(phi[0],phi[2])-2*(2*phi[1]-1))
zero("decoder w,r Jacobian", J(phi[1],phi[2])-4*phi[0]*phi[2])
assert [tuple(p.subs({x:xx,y:yy}) for p in phi) for xx,yy in [(1,0),(-1,-2)]] == [(1,1,0)]*2
checks.append("fixed collision at distinct plane points")
zero("decoded boundary restriction", Fnative.subs({q:0,w:1,r:2*y})-2*lam*y-E.subs(w,1))
nonzero("mutated decoder relation rejected", phi[0]**2*(2*y)-phi[1]*(phi[1]-1))

ws, rs = w+q*q*z, r+(2*w-1)*z+q*q*z*z
zero("shear relation", q*q*rs-ws*(ws-1)-(q*q*r-T))
zero("inverse w composition", ws-q*q*z-w)
zero("inverse r composition", rs-(2*ws-1)*z+q*q*z*z-r)
zero("reverse r composition", (r-(2*w-1)*z+q*q*z*z)+(2*(w-q*q*z)-1)*z+q*q*z*z-r)
zero("reflection relation", (1-w)*(-w)-T)
zero("reflection conjugates shear sign on r", rs.subs(w,1-w)-(r-(2*w-1)*z+q*q*z*z))
nonzero("mutated shear relation rejected", q*q*(r+(2*w-1)*z)-ws*(ws-1)-(q*q*r-T))
taylor = sum(q**(i+2*j)*s.diff(f,w,j)*z**j/s.factorial(j)
             for i,f in rows.items() for j in range(s.degree(f,w)+1))
zero("complete finite Taylor row transform", F.subs(w,ws)-taylor)

# A fixed nonconstant family, exact arithmetic; proof's degree cases are
# controls, not a claim that finite h-degrees establish the theorem.
special = {lam:2,v:3,a:5,b:7,c0:11,c1:13,c2:17,e0:19,e1:23,e2:29,e3:31}
Fs = F.subs(special)
cases = []
for degree, lead in [(0,s.Integer(2)),(1,s.Integer(2)),(2,s.Integer(2)),
                     (3,s.Integer(2)),(3,-s.Rational(1,2)),
                     (3,-s.Rational(1,8)),(4,s.Integer(2))]:
    h = lead*q**degree + (q**(degree-1)+1 if degree else 0)
    expanded = s.Poly(s.expand(q*q*Fs.subs(w,w+q*q*h)),q)
    positive = {k[0]-2:coef for k,coef in expanded.terms() if k[0]>2}
    top = max(positive)
    wdegrees = {k:s.degree(coef,w) for k,coef in positive.items()}
    assert len(positive)>1
    assert not (wdegrees[top] == max(wdegrees.values()) and wdegrees[top]>0)
    assert max(wdegrees.values())>0
    cases.append({"degree_h":degree,"leading_coefficient":str(lead),
                  "max_positive_weight":top,"top_w_degree":int(wdegrees[top]),
                  "max_positive_w_degree":int(max(wdegrees.values()))})
checks.append("all logical shear-leading branches reject one-generator and balanced forms")
special_cancel = s.Poly(s.expand(Fs.subs(w,w+q*q*(-q**3/s.Integer(2)+q*q+1)))*q*q,q,w)
assert special_cancel.coeff_monomial(q**5*w**3) == -3
assert special_cancel.coeff_monomial(q**10*w**2) == s.Rational(3,2)
checks.append("exceptional cancellation retains exact q3w3 and q8w2 witnesses")

corner = F.subs({a:0,c2:0,c1:0,e3:0,e2:0,e1:0})
U = q*A
zero("positive one-generator corner control", corner-H/q**2-(U**3+b*U**2+c0*U+e0))
nonzero("nonconstant E defeats same direct polynomial", corner+w-H/q**2-(U**3+b*U**2+c0*U+e0))
print(json.dumps({"status":"PASS","checks":checks,"shear_controls":cases,
                  "field":"Q(parameters), polynomial identities after clearing displayed q powers",
                  "scope":"identities and finite controls only; universal degree proof is in result.md",
                  "elapsed_seconds":round(time.monotonic()-started,3)},indent=2))
