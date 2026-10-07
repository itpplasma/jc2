"""Behavioral controls of the actual normalized host and residue defect."""
from pathlib import Path
import json
import sympy as s
X,Y,G,w,t,z,Z=s.symbols('X Y G w t z Z')
checks=[]
def eq(name,a,b):
    delta=s.expand(a-b)
    assert delta==0 or s.cancel(delta)==0,name
    checks.append(name)
def truth(name,v):
    assert bool(v),name
    checks.append(name)
def jac(P,Q):
    return s.expand(s.diff(P,X)*s.diff(Q,Y)-s.diff(P,Y)*s.diff(Q,X))
g=X+X**2*Y; P=g**2; Q=g**3+Y
relation=w**2+w-G*Y
eq('whole source carrier map',relation.subs({w:X*Y,G:g}),0)
eq('source determinant actual defect',jac(P,Q),2*g*(1+2*X*Y))
truth('nonconstant source determinant',s.Poly(jac(P,Q),X,Y).total_degree()>0)
eq('target cusp equation and ramification',Q**2-P**3,Y*(2*g**3+Y))
eq('missing prime normalizer relation',relation.subs({Y:0,w:-1}),0)
eq('retained prime normalizer relation',relation.subs({Y:0,w:0}),0)
eq('missing determinant generic residue',(2*G*(1+2*w)).subs({Y:0,w:-1}),-2*G)
truth('missing determinant not zero generically',-2*G!=0)
# Exact open source inverse in the second chart w+1!=0.
ix=G/(w+1)
eq('retained chart inverse X',ix.subs({G:g,w:X*Y}),X)
eq('normalizer gradient forced singular point',relation.subs({G:0,Y:0,w:-s.Rational(1,2)}),-s.Rational(1,4))
# Full finite tower: G^2=P and w^2+w-GY=0, with the two rational fields
# checked algebraically. Universal irreducibility is proved in result.md.
xfrac=w/Y; gfrac=(w**2+w)/Y
eq('fraction-field source G',gfrac,xfrac+xfrac**2*Y)
eq('source coordinate w recovered',xfrac*Y,w)
# Actual branch near the missing line, not just a numerical label.
wminus=(-1-s.sqrt(1+4*z*t))/2
xt=s.series(wminus/t,t,0,5).removeO(); yt=t
truth('actual X valuation -1',xt.coeff(t,-1)==-1)
truth('actual Y valuation +1',yt==t)
eq('missing branch G residue',s.series((xt+xt**2*t),t,0,3).removeO(),z)
# Volume is a generic unit (order zero), including e=1.
eq('source volume leading coefficient',s.diff(xt,z).subs(t,0),-1)
eq('target cusp transverse coefficient',s.diff((z**3+t)**2-z**6,t).subs(t,0),2*z**3)
eq('missing residue parameter field recovered',z**3/z**2,z)
# Direct zero-sum rational row has a nonzero simple pole.
for u,v,k,alpha,b,lam,root in [(1,0,1,2,2,8,-1),(3,1,2,1,1,3,2),(5,2,3,2,2,7,-3)]:
    D=u-v; phi=(Z-root)**k
    h=X**u*Y**v*phi.subs(Z,X*Y); U=1+2*Z+Z**3
    Uxy=U.subs(Z,X*Y)
    H=s.diff(h,Y)*s.diff(Uxy,X)-s.diff(h,X)*s.diff(Uxy,Y)
    eq(f'zero-sum bracket {u,v,k}',H,-D*h*s.diff(U,Z).subs(Z,X*Y))
    rhs=alpha-lam*b*u-lam*b*Z*s.diff(phi,Z)/phi
    eq(f'impossible pole residue {u,v,k}',s.residue(rhs,Z,root),-lam*b*root*k)
    truth(f'nonzero exact residue {u,v,k}',s.residue(rhs,Z,root)!=0)
# Leading sum-zero opposite weights: exact constant-bracket classification.
for N in [1,2,3]:
    f=1+Z+Z**2; gg=2-Z
    PP=X**N*f.subs(Z,X*Y); QQ=Y**N*gg.subs(Z,X*Y)
    expected=N*Z**(N-1)*(N*f*gg+Z*s.diff(f*gg,Z))
    eq(f'opposite-weight bracket N={N}',jac(PP,QQ),expected.subs(Z,X*Y))
# Genuine arbitrary-degree auto controls have inverse maps and some polar
# output at a raw balanced valuation, so they are not actual affine primes.
U,V=s.symbols('U V')
for m,k in [(2,2),(3,5),(7,2)]:
    PP=X+Y**m; QQ=Y+PP**k
    iy=V-U**k; ix=U-iy**m
    eq(f'automorphism determinant {m,k}',jac(PP,QQ),1)
    eq(f'automorphism inverse X {m,k}',ix.subs({U:PP,V:QQ},simultaneous=True),X)
    eq(f'automorphism inverse Y {m,k}',iy.subs({U:PP,V:QQ},simultaneous=True),Y)
    eq(f'automorphism forward P {m,k}',PP.subs({X:ix,Y:iy},simultaneous=True),U)
    eq(f'automorphism forward Q {m,k}',QQ.subs({X:ix,Y:iy},simultaneous=True),V)
    along=s.expand(PP.subs({X:1/t,Y:z*t},simultaneous=True))
    eq(f'raw balanced valuation has polar output {m,k}',along.coeff(t,-1),1)
report={'status':'PASS','checks':len(checks),'sympy':s.__version__,'scope':'Actual complete normalizer and unramified balanced cusp control; nonconstant determinant exposed; zero-sum row pole residues; opposite-top brackets and genuine arbitrary-degree auto transports. Universal exclusion needs independent reconstruction.'}
Path(__file__).with_name('checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
