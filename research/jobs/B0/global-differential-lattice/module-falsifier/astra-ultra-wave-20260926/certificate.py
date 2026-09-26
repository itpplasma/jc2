#!/usr/bin/env python3
"""Exact finite formula audit; the universal statements are proved in result.md."""
import json
from pathlib import Path
import sympy as s

x, y, t, u, w = s.symbols("x y t u w")
I = s.I
z = x*x + 1
h = x*y - 1
P = z*z
Q = z**3 + h/(4*x*x*z)
g = h + 8*x*x*z**4
T = Q*Q - P**3

def equal(a, b):
    assert s.cancel(a-b) == 0, (a, b)

def jac(p, q, a, b):
    return s.cancel(s.diff(p,a)*s.diff(q,b)-s.diff(p,b)*s.diff(q,a))

def order_at(expr, var, point):
    num, den = s.fraction(s.cancel(expr))
    def multiplicity(poly):
        poly = s.Poly(poly, var, extension=I)
        for k in range(poly.degree()+1):
            if s.simplify(s.diff(poly.as_expr(),var,k).subs(var,point)) != 0:
                return k
        raise AssertionError("zero rational function")
    return multiplicity(num)-multiplicity(den)

def order_generic(expr, var, point):
    # Coefficients rational in y are generic along the source divisor.
    num, den = s.fraction(s.cancel(expr))
    def multiplicity(poly):
        for k in range(s.degree(poly,var)+1):
            if s.simplify(s.diff(poly,var,k).subs(var,point)) != 0:
                return k
        raise AssertionError("zero rational function")
    return multiplicity(num)-multiplicity(den)

equal(jac(P,Q,x,y), 1)
equal(T, h*g/(16*x**4*z*z))
matrix_rows=[]
for a, expected in [(0,[1,-3,-1]),(I,[1,-2,-1]),(-I,[1,-2,-1])]:
    vals=[order_generic(f,x,a) for f in [s.diff(P,x),s.diff(Q,x),s.diff(Q,y)]]
    assert vals == expected
    first=min(vals)
    matrix_rows.append({"prime":str(x-a),"orders":vals,"exponents":[first,-first]})

# Recompute all marked normalization defects, not only the clean contacts.
punctures=[]
for prime, yy, zi in [(h,1/x,z),(g,1/x-8*x*z**4,-z)]:
    H=s.cancel(s.cancel(T/prime).subs(y,yy))
    eta=s.cancel(1/s.diff(prime,y).subs(y,yy))
    equal(P.subs(y,yy),zi**2)
    equal(Q.subs(y,yy),zi**3)
    equal(H*s.diff(zi,x),zi**2*eta)
    orders=[]
    for a in [0,I,-I]:
        ev=order_at(eta,x,a)
        hv=order_at(H,x,a)
        orders.append([str(a),ev,hv,ev-hv])
    ev=order_at(-eta.subs(x,1/w)/w**2,w,0)
    hv=order_at(H.subs(x,1/w),w,0)
    orders.append(["infinity",ev,hv,ev-hv])
    assert [r[3] for r in orders] == [1,-2,-2,1]
    punctures.append({"factor":"h" if prime==h else "g","orders":orders})

# Complete two-generator log matrix and its actual common source embedding.
J=s.Matrix([[s.diff(P,x),s.diff(P,y)],[s.diff(Q,x),s.diff(Q,y)]])
C=s.Matrix([[-3*P**2,2*Q],[3*Q,-2*P]])/(6*T)
theta=(C*J).applyfunc(s.cancel)
equal(theta.det(),-1/(6*T))
equal(s.diff(theta[1,1],x)-s.diff(theta[1,0],y),1/(6*T))
equal(s.diff(theta[0,1],x)-s.diff(theta[0,0],y),0)

# Pair-preserving polynomial repair, with both factors and the source volume.
zz=t*t+1
back={x:t,y:1/t+4*t*zz*u}
Pr=s.cancel(P.subs(back,simultaneous=True))
Qr=s.cancel(Q.subs(back,simultaneous=True))
equal(Pr,zz**2)
equal(Qr,zz**3+u)
equal(T.subs(back,simultaneous=True),u*(u+2*zz**3))
equal(h.subs(back,simultaneous=True),4*t*t*zz*u)
equal(g.subs(back,simultaneous=True),4*t*t*zz*(u+2*zz**3))
equal(jac(Pr,Qr,t,u),4*t*zz)
equal(jac(t,back[y],t,u),4*t*zz)
equal((h/(4*x*x*z)).subs(back,simultaneous=True),u)
ramification=[]
for a,c in [(0,1),(I,0),(-I,0)]:
    e=order_at(Pr-c,t,a)
    j=order_at(jac(Pr,Qr,t,u),t,a)
    assert (e,j)==(2,1)
    assert s.diff(Qr.subs(t,a),u)==1
    ramification.append({"E":str(t-a),"P_value":c,"e":e,"J_order":j})
for a in [I,-I]:
    assert order_at(2*zz**3,t,a)==3

# Independent calibrations: actual polynomial Keller pair and altered J.
assert jac(x,y+x*x,x,y)==1
mutated=s.factor(jac(P,Q+y,x,y))
equal(mutated,1+4*x*z)
assert mutated != 1
assert jac(Pr,Qr,t,u) != 1
out={"status":"all exact assertions passed","field":"Q(i)",
     "variables":["x,y","t,u"],"source_matrix":matrix_rows,
     "complete_punctures":punctures,"restored_divisors":ramification,
     "repair_J":str(s.factor(jac(Pr,Qr,t,u))),"mutated_J":str(mutated),
     "scope":"finite formula checks; universal admission and DVR obstruction proved in result.md"}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"status":out["status"],"primes":3,"factors":2,
                  "punctures_each":4,"restored_divisors":3}))
