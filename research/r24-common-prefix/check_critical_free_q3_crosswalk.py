#!/usr/bin/env python3
"""Exact crosswalk of the banked critical-free witnesses against the R24 q=3 face-root hypothesis."""
import json, math
import sympy as s

x,y,t,z=s.symbols("x y t z")

def swap_xy(expr):
    q=s.Symbol("__q")
    return s.expand(expr.subs({x:q,y:x}).subs({q:y}))

# Briancon, printed in the repository's literature audit.
g=1+x*y
briancon=s.expand(x**2*g**4+3*x*g**3+(3-s.Rational(8,3)*x)*g**2-4*g+y)

# Artal-Cassou-Nogues-Luengo degree-10 witness.
s1=x*y+1
p1=x*s1+1
u1=s1**2+y
acl10=s.expand(p1**2*u1-s.Rational(7,9)*p1*s1+s.Rational(1,9)*s1)

# Their degree-16 witness with no dead branch.
s2=x**2*y+1
p2=x**2*s2+1
u2=s2**2+y
acl16=s.expand(p2**2*u2-s.Rational(7,9)*u2*x**2+s2/9)

rows=[]
checks=0
for name,f in (("Briancon",briancon),("ACL-10",acl10),("ACL-16",acl16)):
    raw=s.Poly(f,x,y)
    oriented=swap_xy(f) if raw.degree(x)>raw.degree(y) else f
    P=s.Poly(oriented,x,y)
    dx,dy=P.degree(x),P.degree(y)
    r=math.gcd(dx,dy)
    u,v=dx//r,dy//r
    Delta=2*v-u

    # Recheck critical-point-free exactly.
    gb=s.groebner([s.diff(oriented,x),s.diff(oriented,y)],x,y,order="lex")
    assert list(gb.exprs)==[s.Integer(1)]
    checks+=1

    expr=s.expand(oriented.subs({x:t*z,y:t**-2/z}))
    pieces=s.Add.make_args(expr)
    minpow=min(int(q.as_powers_dict().get(t,0)) for q in pieces)
    assert minpow==-r*Delta
    checks+=1
    lead=s.factor(sum(q/t**minpow for q in pieces if int(q.as_powers_dict().get(t,0))==minpow))

    if name in ("Briancon","ACL-10"):
        assert (u,v,r,Delta)==(2,3,2,4)
        assert s.simplify(lead-z**-2)==0
    else:
        assert (u,v,r,Delta)==(1,3,4,5)
        assert s.simplify(lead-z**-8)==0
    checks+=2

    # Pure Laurent monomials have no root on C*.
    num=s.together(lead).as_numer_denom()[0]
    assert s.Poly(num,z).degree()==0
    checks+=1
    rows.append({"name":name,"uvr":[u,v,r],"Delta":Delta,"lead":str(lead)})

print(json.dumps({
    "status":"PASS",
    "assertions":checks,
    "witnesses":rows,
    "conclusion":"the banked critical-free support witnesses have no finite nonzero root on the R24 outer face, so they do not falsify the narrower q=3 leakage-plus-submersion target"
},indent=2))
