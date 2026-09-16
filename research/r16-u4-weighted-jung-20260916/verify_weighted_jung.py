#!/usr/bin/env python3
"""Exact regression checks, not a substitute for the all-degree written proofs."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as s

q,w,r,t,u,v=s.symbols('q w r t u v')
T=w*(w-1)
checks:dict[str,int]={}
def eq(a,b,group):
    assert s.cancel(a-b)==0,(group,s.factor(a-b))
    checks[group]=checks.get(group,0)+1

def bracket(f,g):
    return s.expand(q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q)))

def ambient(f,g):
    return (q*q*(s.diff(f,q)*s.diff(g,w)-s.diff(f,w)*s.diff(g,q))
      +(2*w-1)*(s.diff(f,q)*s.diff(g,r)-s.diff(f,r)*s.diff(g,q))
      +2*q*r*(s.diff(f,w)*s.diff(g,r)-s.diff(f,r)*s.diff(g,w)))

def laurent(f):
    out={}
    for term in s.Add.make_args(s.expand(f)):
        k=int(term.as_powers_dict().get(q,0))
        out[k]=s.expand(out.get(k,0)+term/q**k)
    return {k:h for k,h in out.items() if h!=0}

def regular(f):
    for k,h in laurent(f).items():
        assert s.denom(s.cancel(h))==1
        if k<0:
            assert s.rem(h,T**((-k+1)//2),w)==0
    checks['literal_B2_membership']=checks.get('literal_B2_membership',0)+1

# Independent ambient-surface oracle for the localization and all signs.
basis=[q,w,r,q*r,w*r,q*q+w*r,r*r+q*w,q*r*r+w*w]
for f in basis:
    for g in basis:
        fl=f.subs(r,T/q**2);gl=g.subs(r,T/q**2)
        eq(ambient(f,g).subs(r,T/q**2),bracket(fl,gl),'ambient_vs_localization')

# Exact fixed-F chain rule, not an assumed Darboux sign.
f=q**2*(w+1)+T**3/q**4+w
G=q**3+w*q+T**5/q**6
fixed=s.diff(G,w)-s.diff(G,q)*s.diff(f,w)/s.diff(f,q)
eq(fixed,bracket(f,G)/(q*q*s.diff(f,q)),'fixed_f_chain_rule')

# Leading coefficient is unchanged by arbitrary higher weights or by h=1+O(t).
R=T*(w+2)
for a in range(1,9):
    f=(R/q)**a+(w+3)*(R/q)**(a-1)+(w*w+1)*q+w*q**2
    regular(f)
    qt=t*R*(1+(w+2)*t+(w*w+1)*t*t)
    fq=s.diff(f,q).subs(q,qt)
    leading=s.limit(1/(qt**2*fq*t**(a-1)),t,0)
    eq(leading,-1/(a*R),'leading_negative_end_coefficient')

# Independent low-order formal inversion in v=R/q: F=v^a+C*v^(a-1)+D.
# q=tR*(1+h1*t+h2*t^2+...), all identities are symbolic in C,D.
C,D,z=s.symbols('C D z')
for a in range(1,7):
    h1,h2=s.symbols('h1 h2')
    h=1+h1*t+h2*t*t
    expr=h**(-a)+C*t*h**(1-a)+D*t**a-1
    ser=s.series(expr,t,0,3).removeO().expand()
    h1v=s.solve(ser.coeff(t,1),h1)[0]
    h2v=s.solve(ser.coeff(t,2).subs(h1,h1v),h2)[0]
    eq(ser.subs({h1:h1v,h2:h2v}),0,'formal_implicit_coefficients')
    # Leading 1/(q^2 Fq) using the solved first coefficients.
    hh=h.subs({h1:h1v,h2:h2v})
    qh=t*z*hh
    ff=(z/q)**a+C*(z/q)**(a-1)+D
    leading=s.limit(1/(qh**2*s.diff(ff,q).subs(q,qh)*t**(a-1)),t,0)
    eq(leading,-1/(a*z),'formal_inversion_differential')

# Root multiplicities in g R A' - R' A = g R.
for gg in range(1,9):
    for mm in range(1,12):
        if mm!=gg:
            eq((gg-mm)*s.Rational(gg,gg-mm),gg,'root_slope_identity')

# Explicit algebraic-primitive controls. They prevent promoting a necessary
# exact-differential condition to a universal obstruction.
AA=-2*T*(2*w-1);RR=T**3
eq(2*RR*s.diff(AA,w)-s.diff(RR,w)*AA,2*RR,'surviving_algebraic_primitive')
for gg in range(2,9):
    H=w**gg-1;RR=H**(gg+1);AA=-w*H
    eq(gg*RR*s.diff(AA,w)-s.diff(RR,w)*AA,gg*RR,'surviving_algebraic_primitive')
RR=w**3*(w-1);AA=2*T
eq(2*RR*s.diff(AA,w)-s.diff(RR,w)*AA,2*RR,'surviving_algebraic_primitive')
# All-genus endpoint controls with fixed bottom depths (4,6).
# The symbolic construction is proved in note 03; these are finite regressions.
for nn in range(2,10):
    LL=w**nn*(w-1)
    cc=s.Rational((nn+1)**(nn+1),nn**nn)
    HH=cc+1/LL
    AA=s.cancel(2*HH/s.diff(HH,w))
    RR=s.cancel(AA**2/HH)
    assert s.Poly(AA,w).degree()==nn+2
    assert s.Poly(RR,w).degree()==2*nn+4
    checks['all_genus_endpoint_controls']=checks.get('all_genus_endpoint_controls',0)+2
    eq(2*RR*s.diff(AA,w)-s.diff(RR,w)*AA,2*RR,'all_genus_endpoint_controls')
    PP=s.cancel((cc*LL+1)/((nn+1)*w-nn)**2)
    assert s.Poly(PP,w).degree()==nn-1 and s.gcd(PP,s.diff(PP,w))==1
    assert PP.subs(w,0)!=0 and PP.subs(w,1)!=0
    checks['all_genus_endpoint_controls']+=2
    regular(RR**2/q**4);regular(RR**3/q**6)
    branch_points=(nn-1)+1+(nn%2)
    assert (branch_points-2)//2==(nn-1)//2
    checks['all_genus_endpoint_controls']+=1
# Rational primitive can exist with one root; the two-root hypothesis matters.
for mm in range(2,10):
    eq(s.diff(w**(1-mm)/s.Integer(1-mm),w),w**(-mm),'one_root_falsifier')
# In the two-root examples a nonzero residue rules out rational exactness.
for RR in [T,T*T,T**3,T*(w+2),w**3*(w-1)**2]:
    residues=[s.residue(1/RR,w,root) for root in s.roots(RR,w)]
    assert any(x!=0 for x in residues)
    checks['two_root_residue_controls']=checks.get('two_root_residue_controls',0)+1

# Legal shears preserve both the literal ring and the full bracket.
f=q*(w+1)+r*r+w*r;G=q*q+w+r**3
fl=s.expand(f.subs(r,T/q**2));gl=s.expand(G.subs(r,T/q**2))
for power in range(1,6):
    out=gl-s.Rational(2,3)*fl**power
    regular(out)
    eq(bracket(fl,out),bracket(fl,gl),'target_shear_full_bracket')

# First surviving negative-depth data (4,6); NOT a completed pair.
f0=T**6/q**4;g0=T**9/q**6
regular(f0);regular(g0)
eq(bracket(f0,g0),0,'bottom_4_6_control')
AA=-2*T*(2*w-1);RR=T**3
eq(2*RR*s.diff(AA,w)-s.diff(RR,w)*AA,2*RR,'bottom_4_6_control')
assert min(laurent(f0))==-4 and min(laurent(g0))==-6
checks['bottom_4_6_control']+=1

# Generic divisorial valuations do not carry JD even on the identity plane map.
# The chart is birational, but NOT a legal polynomial source automorphism.
H=1+w/q**6
x=q*q*H;y=q**3*H*H
X,Y=s.symbols('X Y')
Q=X*X/Y;W=X**9/Y**4-X**12/Y**6
eq(Q.subs({X:x,Y:y},simultaneous=True),q,'birational_valuation_control')
eq(W.subs({X:x,Y:y},simultaneous=True),w,'birational_valuation_control')
Jxy=s.diff(x,q)*s.diff(y,w)-s.diff(x,w)*s.diff(y,q)
eq(Jxy,q**(-2)*H**2,'birational_valuation_control')
eq(bracket(x,y),H**2,'birational_valuation_control')
assert max(laurent(x))==2 and max(laurent(y))==3
checks['birational_valuation_control']+=1
# The actual plane Poisson bracket in this rational chart is q^2/H^2.
eq(q*q/H**2*Jxy,1,'birational_valuation_control')

result={'status':'PASS','assertions':sum(checks.values()),'groups':checks,
        'sympy':s.__version__,
        'scope':'Exact regression evidence only; universal assertions use the written proof.',
        'terminal_verdict':'OPEN',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(result,indent=2))
