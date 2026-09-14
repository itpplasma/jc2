#!/usr/bin/env python3
"""m=3 endgame under r-collapse (s-coordinate-reduction.md section 4), ring version.
Collapsed family in v = w - alpha, M = -v^3:
  A = rM + N, N = -v^2 + alpha v + H;  B = r B1 + B0, B1 = z v^2 + p1 v + p0, B0 = z v + c0;
  C = r^2 C2 + r C1 + C0, C2 = q2 v^2 + q1 v + q0, C1 = z0 v^2 + r1 v + r0, C0 = z0 v + e0.
F = M^3 r^3 + F2 r^2 + F1 r + F0, s = M r + T0, T0 = F2/(3M^2), F = s^3 + D1 s + D0 with
  D1 = -F1 v^-3 - F2^2 v^-12 /3 =: Dh1/(3 v^12),  Dh1 = -3 F1 v^9 - F2^2,
  D0 = F0 + F1 F2 v^-9 /3 + 2 F2^3 v^-18 /27 =: Dh0/(27 v^18), Dh0 = 27 F0 v^18 + 9 F1 F2 v^9 + 2 F2^3.
Rows: 3 t1' = kappa/M^2 = kappa v^-6, 3 t2' = kappa (w/M - T0/M^2), w = v + alpha,
t_l = [s^-l] (F^{n/3} + sum_{k<n, 3 not | k} c_k F^{k/3}).  Output: msolve inputs (Q, F_32003)."""
import sys, math, sympy as S
from sympy.polys.rings import ring
from pathlib import Path
OUT=Path.home()/'data'/'jc2-scratch'/'m3'
n=int(sys.argv[1]) if len(sys.argv)>1 else 4
modes=[k for k in range(1,n) if k%3]
names=['v','alpha','H','z','p1','p0','c0','q2','q1','q0','z0','r1','r0','e0']+[f'c{k}' for k in modes]+['a1','a2','kappa']
R,*g=ring(names,S.QQ); G=dict(zip(names,g)); v=G['v']
# generic tails as polynomials in D1, D0
u,d1,d0=S.symbols('u D1 D0')
def tails(k):
    ser=S.series((1+d1*u**2+d0*u**3)**S.Rational(k,3),u,0,k+3).removeO(); ex=S.expand(ser*u**(-k))
    return {1:S.Poly(ex.coeff(u,1),d1,d0),2:S.Poly(ex.coeff(u,2),d1,d0)}
T={k:tails(k) for k in modes+[n]}
# Laurent elements as (poly, k) meaning poly / v^k
def add(x,y):
    (p,k),(q,l)=x,y; m=max(k,l); return (p*v**(m-k)+q*v**(m-l),m)
def mul(x,y): return (x[0]*y[0],x[1]+y[1])
def scal(c,x): return (x[0]*R(c),x[1])
M=-v**3; al,H,z,p1,p0,c0,q2,q1,q0,z0,r1,r0,e0,a1,a2,kap=[G[s_] for s_ in ['alpha','H','z','p1','p0','c0','q2','q1','q0','z0','r1','r0','e0','a1','a2','kappa']]
N=-v**2+al*v+H; B1=z*v**2+p1*v+p0; B0=z*v+c0; C2=q2*v**2+q1*v+q0; C1=z0*v**2+r1*v+r0; C0=z0*v+e0
F2=3*M**2*N+M*B1+C2; F1=3*M*N**2+M*B0+N*B1+C1; F0=N**3+N*B0+C0
Dh1=-3*F1*v**9-F2**2; Dh0=27*F0*v**18+9*F1*F2*v**9+2*F2**3
D1=(Dh1*R(S.Rational(1,3)),12); D0=(Dh0*R(S.Rational(1,27)),18)
# check Tschirnhausen: (M r + T0)^3 + D1 (M r + T0) + D0 == F  (multiply by 27 v^18 = 3^3 M^6 ... do with rational functions in sympy on a numeric point)
def evalL(x,pt):
    p,k=x; return S.Rational(str(p.as_expr().subs(pt))) / S.Integer(pt[S.Symbol('v')])**k if False else None
def tail_poly(P):
    acc=(R(0),0)
    for (a,b),c in P.terms():
        term=(R(S.Rational(c)),0)
        for _ in range(a): term=mul(term,D1)
        for _ in range(b): term=mul(term,D0)
        acc=add(acc,term)
    return acc
t1=tail_poly(T[n][1]); t2=tail_poly(T[n][2])
for k in modes:
    ck=G[f'c{k}']
    x=tail_poly(T[k][1]); t1=add(t1,(x[0]*ck,x[1])); y=tail_poly(T[k][2]); t2=add(t2,(y[0]*ck,y[1]))
# right-hand sides
rhs1=add((a1,0),(kap*R(S.Rational(-1,15)),5))
# rhs2 = a2 + (kappa/3)[ v^-1 + alpha v^-2/2 - (1/3) sum_j f_j v^(j-11)/(j-11) ]
rhs2=add((a2,0),(kap*R(S.Rational(1,3)),1)); rhs2=add(rhs2,(kap*al*R(S.Rational(1,6)),2))
F2p=F2  # polynomial in v with coefficients in the other variables
for mon,c in F2.terms():
    j=mon[0]; coef=R({tuple([0]+list(mon[1:])):c})  # strip v power
    assert j!=11
    rhs2=add(rhs2,(kap*coef*R(S.Rational(-1,9)),11-j) if 11-j>=0 else (kap*coef*v**(j-11)*R(S.Rational(-1,9)),0))
    rhs2=(rhs2[0],rhs2[1])
# scale: the term above should be divided by (j-11): redo properly
rhs2=add((a2,0),(kap*R(S.Rational(1,3)),1)); rhs2=add(rhs2,(kap*al*R(S.Rational(1,6)),2))
for mon,c in F2.terms():
    j=mon[0]; coef=R({tuple([0]+list(mon[1:])):c})*R(S.Rational(-1,9))*R(S.Rational(1,j-11))*kap
    rhs2=add(rhs2,(coef,11-j))
E1=add(t1,scal(-1,rhs1)); E2=add(t2,scal(-1,rhs2))
eqs=[]
for E in (E1,E2):
    p,k=E
    # coefficients of every power of v must vanish
    byv={}
    for mon,c in p.terms():
        byv.setdefault(mon[0],[]).append((tuple([0]+list(mon[1:])),c))
    for j,terms in byv.items():
        eqs.append(R(dict(terms)))
print(f'n={n}: {len(eqs)} coefficient equations in {len(names)-1} unknowns; pole depth t1 {t1[1]}, t2 {t2[1]}',flush=True)
small=[e for e in eqs if len(e)<=3]
for e in small[:12]: print('  small:',e.as_expr())
# msolve export with eta*kappa=1
V=names[1:]+['eta']
def ms(pe):
    L=1
    for mon,co in pe.terms(): L=math.lcm(L,int(S.Rational(co).q))
    out=[]
    for mon,co in pe.terms():
        co=S.Rational(co)*L; m='*'.join(f'{x}^{e}' if e>1 else x for x,e in zip(names,mon) if e and x!='v')
        out.append(f'{co.p}'+('*'+m if m else ''))
    return '+'.join(out).replace('+-','-')
P=[ms(e) for e in eqs]+['eta*kappa-1']
for name,ch in ((f'collapsed_m3n{n}_Q.ms','0'),(f'collapsed_m3n{n}_fp.ms','32003')):
    open(OUT/name,'w').write(','.join(V)+'\n'+ch+'\n'+',\n'.join(P)+'\n')
print('written',OUT/f'collapsed_m3n{n}_Q.ms',flush=True)
