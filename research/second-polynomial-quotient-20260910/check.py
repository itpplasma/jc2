#!/usr/bin/env python3
"""Exact self-audit of the second quotient and source-character boundary.

Uses SymPy and the same-owner predecessor's independent rational series
implementation. No test count substitutes for the written all-degree proofs.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import importlib.util
import json
import math
import random
import sympy as s

HERE=Path(__file__).resolve().parent
PRE=HERE.parent/'polynomial-part-carry-20260910'/'check_series.py'
spec=importlib.util.spec_from_file_location('predecessor_series',PRE)
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
counts=Counter()
def verify(group, condition):
    if not condition: raise AssertionError(group)
    counts[group]+=1

def symbolic():
    L,E,Pi,N,D,H,J,K,M,V,Om=s.symbols('L E Pi N D H J K M V Om')
    a={r:s.Symbol('a'+str(r).replace('-','m')) for r in range(-5,10)}
    a[9]=s.Integer(1)
    u,v,w,b,c,d,e=(a[r] for r in (5,4,3,8,7,2,1))
    F={k:s.Integer(0) for k in range(1,8)}
    for r in a:
        for i in range(5):
            for j in range(5):
                k=5*i+6*j-r
                if k in F:
                    F[k]+=a[r]*s.binomial(s.Rational(r,6),i+j)*s.binomial(i+j,i)*L**i*E**j
    F={k:s.expand(x) for k,x in F.items()}
    verify('universal_syzygy',s.expand(F[6]+L*F[1]/6)==0)
    A4=16*b/27;B4=(189*c-256*b*b)/729
    C4=-32*b*(189*c-128*b*b)/19683
    A5=7*c/27;B5=-112*b*c/729
    C5=-(3645*u+1323*c*c-1792*c*b*b)/19683
    U=s.expand(A4*C4-C5)
    R4=s.Poly(s.expand(F[4]-A4*F[3]-B4*F[2]-C4*F[1]),L,E)
    R5=s.Poly(s.expand(F[5]-A5*F[3]-B5*F[2]-C5*F[1]),L,E)
    verify('quadratic_cross_relations',R4.total_degree()<=1)
    verify('quadratic_cross_relations',R5.total_degree()<=1)
    eta=R4.coeff_monomial(E);theta=R4.coeff_monomial(L)
    kappa=R5.coeff_monomial(E)
    verify('parameter_compatibility',s.expand(kappa-theta-A4*eta-5*u*U/6)==0)
    f={1:Pi*D-H,2:H*D-J,3:J*D-K,4:K*D-M+N/6,5:M*D+V/6-Om}
    qK=A4*J+B4*H+C4*Pi;qM=A5*J+B5*H+C5*Pi
    r4=s.expand((f[4]-A4*f[3]-B4*f[2]-C4*f[1]).subs({K:qK,M:qM},simultaneous=True))
    r5=s.expand((f[5]-A5*f[3]-B5*f[2]-C5*f[1]).subs({K:qK,M:qM},simultaneous=True))
    verify('corrected_quotient_remainders',s.expand(r4-U*Pi-N/6)==0)
    verify('corrected_quotient_remainders',s.expand(r5+5*u*H/27-A5*C4*Pi-V/6+Om)==0)
    A0,B0,C0,D0=s.symbols('A0 B0 C0 D0')
    sub=A0*L+B0*Pi+C0*N+D0
    alpha0=2*A0+A4;beta0=3*B0/4
    obstruction=s.Poly(s.expand(F[2].subs(E,sub)-alpha0*F[1].subs(E,sub)-beta0*L*Pi),L,Pi,N)
    quadratic={mon:coef for mon,coef in obstruction.terms() if sum(mon)>1}
    verify('unique_LN_obstruction',set(quadratic)=={(1,0,1)})
    verify('unique_LN_obstruction',s.expand(quadratic[(1,0,1)]-3*C0/4)==0)
    et=s.symbols('et',nonzero=True)
    verify('unique_LN_obstruction',s.simplify((3*C0/4).subs(C0,1/(6*et))-1/(8*et))==0)
    n,vL,vP,v0,gL,gP,g0=s.symbols('n vL vP v0 gL gP g0')
    lhs=n*(Pi*(L*Pi-vL*L-vP*Pi-v0)/n-s.Rational(3,8)*L**2-gL*L-gP*Pi-g0)
    rhs=L*(Pi**2-vL*Pi-n*gL-3*n*L/8)-vP*Pi**2-(v0+n*gP)*Pi-n*g0
    verify('boundary_composition_identity',s.expand(lhs-rhs)==0)
    z,t,x,y=s.symbols('z t x y')
    original=x**30*y**54+x**9*y**15
    verify('actual_source_control',s.expand(original.subs({x:z**9,y:t/z**5})-t**54-z**6*t**15)==0)
    verify('actual_source_control',s.diff(original,x).subs({x:0,y:0})==0 and s.diff(original,y).subs({x:0,y:0})==0)
    verify('fixed_constant_control',s.diff(z**18/16,z)!=0)


def rational():
    rng=random.Random(202609102030)
    configs=[(3,2,2),(6,4,5),(9,6,8),(11,8,10),(13,9,11),(9,7,8)]
    for case,(beta,ss,epsilon) in enumerate(configs):
        D=[Q(rng.randrange(-1,2)) for _ in range(beta)]+[Q(1)]
        L=[Q(rng.randrange(-1,2)) for _ in range(ss)]+[Q(2)]
        E=[Q(rng.randrange(-1,2)) for _ in range(epsilon)]+[Q(1)]
        a={r:Q(rng.randrange(-2,3)) for r in range(-5,10)};a[9]=Q(1)
        if case%2==0:a[5]=Q(0)
        F=p.blocks(L,E,a);R=p.add(p.mul(L,D),E)
        Pi=p.scale(p.pp(p.power(L,2),D,1),Q(3,8))
        N=p.pp(p.mul(L,Pi),D,1)
        V=p.add(p.mul(L,Pi),p.scale(p.mul(N,D),-1))
        H=p.pp(F[2],D,1)
        h=2*ss-beta;j=3*ss-2*beta
        verify('quotient_degrees',len(Pi)-1==h and len(N)-1==j)
        verify('quotient_degrees',V==[0] or len(V)-1<beta)
        verify('fourth_correction',p.pp(F[6],D,2)==p.scale(N,-Q(1,6)))
        Om=p.add(p.add(p.scale(p.pp(p.mul(L,H),D,1),Q(1,6)),p.scale(p.pp(p.mul(p.power(L,2),E),D,2),-Q(3,16))),p.scale(p.pp(p.power(L,3),D,2),-Q(4,81)*a[8]))
        verify('omega_degree',Om==[0] or len(Om)-1<h)
        q1=p.add(p.add(F[1],p.scale(p.mul(Pi,D),-1)),H)
        lhs=p.add(p.pp(F[6],D,1),p.pp(F[7],D,2))
        rhs=p.add(p.add(p.scale(p.mul(L,Pi),-Q(1,6)),Om),p.scale(p.pp(p.mul(L,q1),D,1),-Q(1,6)))
        verify('raw_fifth_correction',lhs==rhs)
        T=p.tails(D,R,a,5*beta)
        for power in range(1,6):
            raw=p.scale(p.mul(Pi,p.power(D,power)),-1)
            for k in range(1,8):
                part=p.mul(F[k],p.power(D,power-k)) if k<=power else p.pp(F[k],D,k-power)
                raw=p.add(raw,part)
            verify('direct_five_polynomial_parts',raw==p.multiplied_tail_part(D,power,T))
        if case in (0,2):
            verify('separate_binomial_oracle',T==p.tails(D,R,a,5*beta,'binomial'))
    # True high-tail points on eta=0; their prescribed scalar is ZERO.
    for dd in (1,2,3,4):
        ell=Q(dd+1)
        D=[Q(0)]*(3*dd)+[Q(1)]
        L=[Q(0)]*(2*dd)+[ell]
        R=p.mul(L,D)
        a={9:Q(1),-4:ell**3/16}
        T=p.tails(D,R,a,25*dd)
        verify('boundary_high_tail_control',all(v==0 for v in T[:-1]))
        verify('boundary_high_tail_control',T[-1]==-7*ell**4/384)
        verify('zero_forced_scalar',T[18*dd-2]==0)
        if dd in (1,3):verify('boundary_binomial_oracle',T==p.tails(D,R,a,25*dd,'binomial'))
    # Next threshold: the LN quotient really is present.
    D=[Q(0)]*4+[Q(1)];L=[Q(0)]*3+[Q(1)]
    Pi=p.scale(p.pp(p.power(L,2),D,1),Q(3,8));N=p.pp(p.mul(L,Pi),D,1)
    verify('next_boundary_control',p.pp(p.mul(L,N),D,1)==[Q(3,8)])
    # Keep the old NONZERO scalar point, outside the new theorems.
    D=[Q(1),Q(0),Q(1)];R=[Q(0),Q(0),Q(0),Q(1)]
    a={9:Q(1),**{r:-Q(3,8*r) for r in range(1,6)},-1:Q(9,8),-2:-Q(9,8),-3:Q(3,8),-4:-Q(1,192),-5:Q(1,192)}
    verify('old_nonzero_scalar_survivor',p.tails(D,R,a,11)==[Q(0)]*10+[Q(1,16)])


def degree_and_character():
    strata=0;monomials=0;characters=0
    for beta in range(3,41):
        for ss in range(1,beta):
            if not beta<2*ss:continue
            h=2*ss-beta
            for i in range(7):
                for j in range(7):
                    for r in range(-5,10):
                        k=5*i+6*j-r
                        if k>=8:
                            assert i+j<=k-5
                            assert i*ss+j*(beta-1)<(k-5)*beta
                            monomials+=1
            if 2*beta<3*ss and 4*ss<3*beta:
                jj=3*ss-2*beta
                assert 0<jj<h<ss<beta and ss+jj<beta
                strata+=1
    verify('bounded_degree_audit',strata>0 and monomials>0)
    for dd in range(2,21):
        beta=3*dd;ss=2*dd
        for alpha in range(1,beta):
            if math.gcd(alpha,beta)!=1:continue
            weight=(-alpha*ss)%beta
            assert weight!=0 and (3*weight)%beta==0
            assert (6*beta-1)%dd!=0
            characters+=1
    verify('bounded_character_audit',characters>0)
    return {'open_band_strata':strata,'later_monomial_checks':monomials,'source_character_cases':characters}


def main():
    symbolic();rational();bounds=degree_and_character()
    print(json.dumps({'status':'PASS','checks':sum(counts.values()),'groups':dict(counts),
          'bounded_audits':bounds,'sympy_version':s.__version__,
          'scope':'universal identities and exact finite controls; author proof, not independent review',
          'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'predecessor_series_sha256':hashlib.sha256(PRE.read_bytes()).hexdigest()},sort_keys=True,indent=2))

if __name__=='__main__':main()
