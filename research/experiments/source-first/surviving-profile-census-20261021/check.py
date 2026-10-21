#!/usr/bin/env python3
"""Exact projected census; local row controls do not construct Keller sources."""
import json, math, platform
from pathlib import Path
import sympy as s
HERE=Path(__file__).resolve().parent
Z,X,Y=s.symbols('Z X Y')
checks=[]
def check(name, assertion):
    assert assertion, name
    checks.append(name)
def prime(n):
    return n>=2 and all(n%k for k in range(2,math.isqrt(n)+1))
def degree_ok(a,b):
    g=math.gcd(a,b)
    return (a<b and b%a!=0 and g>=16 and not prime(g)
            and not (g%2==0 and prime(g//2))
            and (b>=125 or (a,b)==(72,108)))
# Exhaustive integer scalar projection, sorted output degrees, cutoff 124.
# S is the FULL affine pole budget; H=sum infinity residue degrees.
degrees=[]; scalars=[]
for b in range(2,125):
    for a in range(1,b):
        if not degree_ok(a,b): continue
        tau=b//math.gcd(a,b); B=tau*((3+tau-1)//tau)
        degrees.append([a,b])
        for mu in range(4,(b-2-B)//2+1):
            for r in range(1,(b-2-2*mu)//B+1):
                for S in range(r*B,b-2*mu-1,tau):
                    for H in range(1,min(mu,(b-S-2*mu)//2)+1):
                        scalars.append(dict(a=a,b=b,mu=mu,r=r,S=S,H=H,
                                            eta=b-mu-S,infinity_pole_sum=b-S))
check('unique sorted degree pair below 125',degrees==[[72,108]])
check('field degree endpoints',[min(t['mu'] for t in scalars),max(t['mu'] for t in scalars)]==[4,51])
check('scalar norm and strong component budget',all(t['b']==t['mu']+t['eta']+t['S'] and t['eta']>=t['mu']+2*t['H'] and t['S']>=3*t['r'] for t in scalars))
check('positive boundary mu=51',any(t['mu']==51 and t['S']==3 and t['H']==1 for t in scalars))
check('negative mu=52',not any(t['mu']==52 for t in scalars))
check('mutated gcd floor control',not degree_ok(32,48))
check('mutated prime gcd control',not degree_ok(134,201))
check('dividing degrees excluded only by reduced-presentation convention',not degree_ok(72,144))
# Independent enumeration: sum first, no r/S loop order from above.
independent=set()
for mu in range(4,109):
    for H in range(1,mu+1):
        for pole in range(2*mu+2*H,109):
            S=108-pole
            if S<3 or S%3: continue
            for r in range(1,S//3+1): independent.add((mu,r,S,H))
check('independent scalar reconstruction', independent=={(t['mu'],t['r'],t['S'],t['H']) for t in scalars})
# Exact smallest positive-sum infinity integer skeletons, ordered by
# (M,a,e,degree h,p,q,u,v,k,j), h degree <=12. Root coefficients remain free.
skels=[]
for M in range(1,13):
    for a in range(1,M):
        g=math.gcd(M,a);p=M//g;q=a//g;L=p-q
        for e in range(1,7):
            if M-a<2*e+1: continue
            for k in range(1,13//(p+q)+1):
                for u in range(13-(p+q)*k):
                    for v in range(13-(p+q)*k-u):
                        D=p*u-q*v;N=u+v+(p+q)*k
                        if D<=0 or u==v or math.gcd(u,math.gcd(v,k))!=1: continue
                        num=v-u+L*k
                        if num<=0 or num%D: continue
                        j=num//D
                        # single-root stratum phi=(Z-1)^k: all root conditions
                        if L*k==D: continue
                        skels.append((M,a,e,N,p,q,u,v,k,j,D))
skels.sort()
minimum=skels[0]
check('minimum infinity skeleton',minimum==(4,1,1,8,4,1,1,2,1,2,2))
# Solve ALL rows at this smallest M,a,e and N<=8. With k=1 phi has
# just one nonzero root, lawfully rescaled to 1 for this algebraic control.
small=[t for t in skels if t[:3]==(4,1,1) and t[3]<=8]
check('unique minimum integer top',small==[minimum])
# Single-root row solvability has an exact coefficient recurrence.
# R=(Z-1)U; (D*n-(v-u))*U_n=-D*(j-n)*U_(n-1).
solvable=[]
for sk in skels:
    M,a,e,N,p,q,u,v,k,j,D=sk
    A0=v-u
    cs=[-s.Rational(1,A0)]
    for n in range(1,j):
        if D*n==A0: break
        cs.append(-s.Rational(D*(j-n),D*n-A0)*cs[-1])
    if len(cs)!=j: continue
    rr=(Z-1)*sum(c0*Z**n for n,c0 in enumerate(cs))
    phi=(Z-1)**k
    identity=s.expand((v-u)*phi*rr+(p-q)*Z*s.diff(phi,Z)*rr-D*Z*phi*s.diff(rr,Z)-phi)
    check('single-root exact row '+str(sk),identity==0)
    solvable.append(sk)
check('minimum row survives full recurrence',minimum in solvable)
check('negative prime maximum refinement',all(101//math.gcd(101,a)+a//math.gcd(101,a)>72 for a in range(1,95)))
def row(p,q,u,v,k,R,C):
    phi=(Z-1)**k;D=p*u-q*v
    return s.expand((v-u)*phi*R+(p-q)*Z*s.diff(phi,Z)*R-D*Z*phi*s.diff(R,Z)-C*phi)
R=(Z-1)*(2*Z-1)
check('minimal infinity polynomial row',row(4,1,1,2,1,R,1)==0)
check('minimal row deliberately mutated',row(4,1,1,2,1,R+1,1)!=0)
h=X*Y**2*(X*Y**4-1); T=X*Y*R.subs(Z,X*Y**4)
def H(f,t): return s.diff(f,Y)*s.diff(t,X)-s.diff(f,X)*s.diff(t,Y)
check('independent bivariate minimal row',s.expand(H(h,T)-h)==0)
# Earlier smaller-degree top controls, not smallest physical pole order.
check('mu=51 forces unique scalar tuple',[(t['r'],t['S'],t['H'],t['infinity_pole_sum']) for t in scalars if t['mu']==51]==[(1,3,1,105)])
check('mu=51 top degree contradiction twice',all(105//math.gcd(105,a)+a//math.gcd(105,a)>72 for a in range(1,105-2*51)))
check('mu=50 local endpoint exact row',row(35,1,2,19,1,(1-Z)/17,1)==0)
check('positive (3,-1) row',row(3,1,1,0,2,Z-1,1)==0)
check('positive (2,-1) row',row(2,1,1,0,3,Z-1,1)==0)
check('excluded zero cofactor degree',s.Rational(0-1+(2-1)*1,2)==0)
# Negative-sum resonance and its mutated controls.
hn=X*(X**2*Y-1)
Tn=X*Y*(1-X**2*Y/2)/(X**2*Y-1)
check('negative resonant rational row',s.cancel(H(hn,Tn)-hn)==0)
check('resonant uncancelled pole',s.limit((Z-1)*(1-Z/2)/(Z-1),Z,1)==s.Rational(1,2))
check('resonance lL+mD',1*(-1)+1*1==0)
check('mutated resonance coefficient',2*(-1)+1*1!=0)
check('mutated negative row',s.cancel(H(hn,Tn+X*Y)-hn)!=0)
# Volume distinction: t^-M, t^a b(z), coefficient -M*b'(z).
t,z=s.symbols('t z')
def wedge(x,y):return s.expand(s.diff(x,t)*s.diff(y,z)-s.diff(x,z)*s.diff(y,t))
check('negative e=1 nonconstant zero-weight residue',wedge(1/t,t**2*z)==-1)
check('negative constant residue e=2 local volume',wedge(1/t,t**2+t**3*z)==-t)
check('minimal infinity local volume',wedge(t**-4,t+t**6*z)==-4*t)
# The preceding infinity example is NOT the desired volume -3: demonstrate
# an actual correctly ordered jet, rather than reinterpret the failed jet.
check('infinity e=1 corrected jet volume',wedge(t**-4,t+t**2*z)==-4/t**3)
# Genuine unrestricted-degree automorphism controls (symbolic family explained
# in result.md); these finite cases verify all inverse compositions.
for m,k in [(2,2),(3,5),(7,3)]:
    P=X+Y**m;Q=Y+P**k
    r0,s0=s.symbols('r s'); iy=s0-r0**k;ix=r0-iy**m
    check(f'automorphism J {m,k}',s.expand(s.diff(P,X)*s.diff(Q,Y)-s.diff(P,Y)*s.diff(Q,X))==1)
    check(f'inverse x {m,k}',s.expand(ix.subs({r0:P,s0:Q},simultaneous=True)-X)==0)
    check(f'inverse y {m,k}',s.expand(iy.subs({r0:P,s0:Q},simultaneous=True)-Y)==0)
    check(f'inverse P {m,k}',s.expand(P.subs({X:ix,Y:iy},simultaneous=True)-r0)==0)
    check(f'inverse Q {m,k}',s.expand(Q.subs({X:ix,Y:iy},simultaneous=True)-s0)==0)
# Complete whole-plane non-Keller host, never joined to a local exact-J jet.
G=X+X**2*Y;Pn=G**2;Qn=G**3+Y
check('balanced non-Keller full host Jacobian',s.expand(s.diff(Pn,X)*s.diff(Qn,Y)-s.diff(Pn,Y)*s.diff(Qn,X)-2*G*(1+2*X*Y))==0)
summary=dict(status='PASS',base='99051f12edcdfd4173782f9a3c349bbb71d68738',python=platform.python_version(),sympy=s.__version__,checks=len(checks),degree_cutoff=124,degree_pairs=degrees,mu_range=[4,51],refined_mu_envelope=[4,50],scalar_count=len(scalars),local_cutoffs=dict(M=12,e=6,top_degree=12),minimum_infinity_skeleton=minimum,local_single_root_skeleton_count=len(skels),local_single_root_solvable_count=len(solvable),scope='Exact scalar projections and bounded integer single-root skeletons; no simultaneous Keller realization or exhaustive coefficient solution.')
(HERE/'census.json').write_text(json.dumps(dict(summary=summary,scalar_columns=['mu','r','S','H','eta','infinity_pole_sum'],scalars=[[t[k] for k in ['mu','r','S','H','eta','infinity_pole_sum']] for t in scalars],local_single_root_skeletons=skels,local_single_root_solvable=solvable),separators=(',',':'))+'\n')
(HERE/'checks.json').write_text(json.dumps(dict(summary=summary,checks=checks),indent=2)+'\n')
print(json.dumps(summary,indent=2))
