"""Independent behavioral controls; no bounded search certifies the theorem."""
from pathlib import Path
import json
import sympy as s
x,y,U,V,t,z=s.symbols('x y U V t z')
checks=[]
def eq(name,a,b):
    assert s.expand(a-b)==0,name
    checks.append(name)
def truth(name,v):
    assert bool(v),name
    checks.append(name)
def jac(P,Q):
    return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
def pole(a):
    a=s.expand(a)
    return max(-term.as_powers_dict().get(t,0) for term in s.Add.make_args(a))
# Genuine unrestricted-degree two shears and all inverse transports.
for m,k in [(2,2),(3,2),(2,5),(7,3),(11,7)]:
    P=x+y**m; Q=y+P**k
    iy=V-U**k; ix=U-iy**m
    eq(f'J=1 m={m} k={k}',jac(P,Q),1)
    eq(f'inverse y m={m} k={k}',iy.subs({U:P,V:Q},simultaneous=True),y)
    eq(f'inverse x m={m} k={k}',ix.subs({U:P,V:Q},simultaneous=True),x)
    eq(f'forward P m={m} k={k}',P.subs({x:ix,y:iy},simultaneous=True),U)
    eq(f'forward Q m={m} k={k}',Q.subs({x:ix,y:iy},simultaneous=True),V)
    ax=ix.subs({U:1/t,V:z/t},simultaneous=True)
    ay=iy.subs({U:1/t,V:z/t},simultaneous=True)
    eq(f'target infinity x-pole m={m} k={k}',pole(ax),m*k)
    eq(f'target infinity y-pole m={m} k={k}',pole(ay),k)
    vol=s.diff(ax,t)*s.diff(ay,z)-s.diff(ax,z)*s.diff(ay,t)
    eq(f'same volume order m={m} k={k}',vol,-t**-3)
    # This valid inequality on this control is NOT proof for all automorphisms.
    truth(f'large-shear control m={m} k={k}',m*k>=4)
# Necessary exclusion of mu=1: triangular autos violate the claimed m>=4.
for n in [2,3]:
    P=x+y**n; Q=y
    ix=U-V**n; iy=V
    eq(f'triangular Jacobian n={n}',jac(P,Q),1)
    ax=ix.subs({U:1/t,V:z/t},simultaneous=True)
    ay=iy.subs({U:1/t,V:z/t},simultaneous=True)
    eq(f'triangular infinity maximum n={n}',max(pole(ax),pole(ay)),n)
    truth(f'triangular fails gap n={n}',n<4)
    eq(f'triangular source volume n={n}',s.diff(ax,t)*s.diff(ay,z)-s.diff(ax,z)*s.diff(ay,t),-t**-3)
# Exact mixed equality host, with the full same-source Jacobian exposed.
P=x*y**2; Q=x**2*y**5
# Birational on the torus, target ratio Q/P=x*y**3.
ix=U**5/V**2; iy=V/U**2
truth('monomial non-Keller host',jac(P,Q)!=1)
eq('monomial host Jacobian',jac(P,Q),x**2*y**6)
eq('monomial inverse x',ix.subs({U:P,V:Q},simultaneous=True),x)
eq('monomial inverse y',iy.subs({U:P,V:Q},simultaneous=True),y)
ax=ix.subs({U:1/t,V:z/t},simultaneous=True)
ay=iy.subs({U:1/t,V:z/t},simultaneous=True)
eq('mixed equality x pole',pole(ax),3)
eq('mixed equality y value',pole(ay),-1)
eq('mixed equality source form',s.diff(ax,t)*s.diff(ay,z)-s.diff(ax,z)*s.diff(ay,t),-t**-3/z**2)
eq('target/source determinant defect',jac(P,Q).subs({x:ax,y:ay},simultaneous=True),z**2)
eq('mixed equality origin Jacobian',jac(P,Q).subs({x:0,y:0}),0)
# All finite monomials of positive top weight in sample equality profiles
# lack constants/linear terms. Infinite weight spaces are not enumerated.
for e,a in [(1,1),(2,1),(3,3),(7,3)]:
    M=2*e+a
    terms=[x**i*y**j for i in range(0,18) for j in range(0,65) if M*i-a*j==e]
    for T in terms:
        eq(f'origin x-gradient {e},{a},{T}',s.diff(T,x).subs({x:0,y:0}),0)
        eq(f'origin y-gradient {e},{a},{T}',s.diff(T,y).subs({x:0,y:0}),0)
    truth(f'sampled mixed support nonempty e={e} a={a}',len(terms)>0)
# New cofactor nonzero check: no assumption a0*D>L0 is used.
for p,q,a0,b0 in [(2,1,1,1),(3,2,1,1),(5,2,1,2),(7,3,2,1)]:
    D=p*q; L0=p+q; lam=a0+2*b0; total=a0+b0
    truth(f'cofactor K threshold {p},{q},{a0},{b0}',total*D>L0)
    C0=s.Rational(a0,total)*(1-s.Rational(lam*D,L0))
    truth(f'cofactor row nonzero {p},{q},{a0},{b0}',C0!=0)
report={'status':'PASS','checks':len(checks),'sympy':s.__version__,'scope':'Exact automorphism transports, necessary noninvertibility scope, non-Keller mixed equality host, finite origin tests and changed cofactor coefficient. Universal proof requires independent reconstruction.'}
Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
