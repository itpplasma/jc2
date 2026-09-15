#!/usr/bin/env python3
"""R8-8 lemma 7. Predictions recorded before execution.

1. At EVERY admissible b8 label the paper's weight argument leaves only
   eta*sigma in weight 2R, and only sigma^2 in weight 2D.
2. The corrected eta*sigma jet is bounded and has low coefficients
   480/299 and -280*beta8/(299*x3); the uncorrected transport is NOT bounded.
3. The low full Jacobian coefficient is
   -72600*beta8*eta*sigma^2/254449, never zero when eta*sigma != 0.
4. The retained modular residual rows give an explicit sigma^5 certificate.
No Groebner basis; finite tests do not replace the all-Q paper proof.
The derivative oracle uses complete face polynomials, not just low terms.
"""
from __future__ import annotations
from fractions import Fraction
from math import comb
from time import perf_counter
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import GF
import check_r8_alpha1_nonlinear_contraction as nc

COUNT = 0
P = nc.P


def require(ok, message):
    global COUNT
    COUNT += 1
    if not ok:
        raise AssertionError(message)


def mod(x):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, P) % P


def scale(f, a):
    return {k: mod(a)*v % P for k, v in f.items() if mod(a)*v % P}


def shift(f, i, h):
    return {(a+i, b+h): c for (a, b), c in f.items()}


def coefficient_power(poly, exponent, order):
    z = s.Symbol('z')
    return s.Poly(s.expand(sum(s.binomial(exponent, j)*(poly-1)**j
                             for j in range(order+1))), z).nth(order)


def constants():
    z = s.Symbol('z')
    T = sum(s.Rational(55, 55-9*j)*s.binomial(6, j)*z**j for j in range(7))
    require(s.expand(55*T-9*z*s.diff(T,z)-55*(1+z)**6) == 0,
            'source primitive computed from definition')
    f1 = coefficient_power(T, s.Rational(3,11), 1)
    f2 = coefficient_power(T, s.Rational(3,11), 2)
    g1 = coefficient_power(T, s.Rational(8,11), 1)
    g2 = coefficient_power(T, s.Rational(8,11), 2)
    pole = coefficient_power(T, s.Rational(3,11), 3)
    h1 = s.Rational(36*8, 5*8-1)
    aa = s.factor(2*f1-6+h1/2)
    bb = s.factor(g1-5*h1/6)
    cc = s.factor(2*g2-4*aa*g1-6*f1*bb)
    require((f1,f2,g1,g2,pole) == (s.Rational(45,23), s.Rational(19125,19573),
            s.Rational(120,23), s.Rational(217500,19573), s.Rational(215925,3151253)),
            'canonical coefficients from binomial definition')
    require((aa,bb,cc) == (s.Rational(480,299), -s.Rational(280,299),
                           -s.Rational(72600,254449)), 'exact mixed and obstruction constants')
    return f1,g1,g2,pole,cc


def semigroup_checks():
    # Enumerates eta^i sigma^j times an arbitrary positive-5-graded monomial.
    # The third value is its remaining weight, not an assumed existing variable.
    for Q in range(1,121):
        if Q % 5 == 0:
            continue
        E,D,R = 7*Q+5,9*Q+5,8*Q+5
        expected = {
            Q: set(), R:set(), E:{(1,0,0)}, D:{(0,1,0)},
            2*R:{(1,1,0)}, 2*D:{(0,2,0)},
            3*D:{(0,3,0),(1,0,3*D-E)},
            E+2*D:{(0,0,E+2*D),(1,2,0)},
        }
        for W,wanted in expected.items():
            actual={(i,j,W-i*E-j*D) for i in range(W//E+1)
                    for j in range(W//D+1)
                    if W-i*E-j*D>=0 and (W-i*E-j*D)%5==0}
            require(actual==wanted, f'weight semigroup Q={Q} W={W}')


def jet_checks():
    # Actual independently checked finite-field profiles, not an all-root list.
    for Q,A in ((1,[1,1,224,856]),(3,[1,1,838,323])):
        m,n,R = 3*Q+2,8*Q+5,8*Q+5
        B=nc.series(A,n*pow(m,-1,P)%P,11)
        require(B[9]==B[10]==0 and A[3]*B[8]*B[11]%P!=0, 'full profile gap/endpoints')
        F={(m-j*Q,8*m-j*R):a for j,a in enumerate(A) if a}
        G={(n-j*Q,8*n-j*R):a for j,a in enumerate(B[:9]) if a}
        chi=nc.jacobian(F,G)
        require(chi=={(6,0):(-5*A[3]*B[8])%P}, 'FULL face Jacobian from derivatives')
        z=s.Symbol('z')
        T=sum(s.Rational(55,55-9*k)*s.binomial(6,k)*z**k for k in range(4))
        Fj=[];Gj=[]
        for k in range(4):
            pair=[]
            for d,cs in ((m,A),(n,B[:9])):
                terms={}
                for j,aa in enumerate(cs):
                    cc=mod(coefficient_power(T,s.Rational(j,11),k))*aa % P
                    if cc: terms[d-k-j*Q,8*d+k-j*R]=cc
                pair.append(terms)
            Fj.append(pair[0]);Gj.append(pair[1])
            target={(6-k,k):chi[6,0]*comb(6,k)%P}
            actual=nc.plus(*(nc.jacobian(Fj[i],Gj[k-i]) for i in range(k+1)))
            require(actual==target,'FULL canonical source jet from direct differentiation')
        require(all(i>=0 and h>=0 for poly in Fj[:3]+Gj for i,h in poly),
                'first two F jets and all three G jets are polynomial')
        require({mon for mon in Fj[3] if mon[0]<0}=={(-1,4)},
                'the third F jet has exactly the single forbidden monomial')
        fD={(m-j*Q-1,8*m-j*R+1):mod(Fraction(15*j,23))*a%P
            for j,a in enumerate(A) if j and a}
        gD={(n-j*Q-1,8*n-j*R+1):mod(Fraction(15*j,23))*a%P
            for j,a in enumerate(B[:9]) if j and a}
        Zf=scale(shift(nc.derivative(F,1),-1,0),Fraction(1,A[3]))
        Zg=scale(shift(nc.derivative(G,1),-1,0),Fraction(1,A[3]))
        X=[]; raw=[]
        for H,HD,d in ((F,fD,m),(G,gD,n)):
            # Corrected operator from the paper, built with derivatives.
            x=scale(nc.plus(shift(nc.derivative(HD,1),-1,0),
                    scale(shift(nc.derivative(H,1),-2,1),Fraction(2,13)),
                    scale(shift(nc.derivative(H,0),-1,0),-Fraction(16,13))),Fraction(1,A[3]))
            X.append(x)
            wrong=nc.plus(shift(nc.derivative(HD,1),-1,0),
                          scale(shift(nc.derivative(H,1),-2,1),-6))
            raw.append(wrong)
            require(any(h>=8*d for i,h in wrong), 'uncorrected transport violates top row')
            require(all(0<=i<d and 0<=h<8*d and 5*d-R*i+Q*h==2*R for i,h in x),
                    'corrected mixed jet obeys EVERY envelope bound')
        Lmixed=nc.plus(nc.jacobian(X[0],G),nc.jacobian(F,X[1]),
                      nc.jacobian(fD,Zg),nc.jacobian(Zf,gD))
        require(Lmixed=={}, 'ENTIRE mixed eta*sigma Jacobian coefficient')
        require(Zf.get((1,0))==1,'eta is the literal coefficient of r')
        require(X[0].get((0,1))==mod(Fraction(480,299)), 'mixed low F coefficient')
        require(X[1].get((3,0))==mod(-Fraction(280,299)*Fraction(B[8],A[3])),
                'mixed low G coefficient')


def certificate_check(cc,pole):
    model=nc.contract((8,5,1,5,13,[1,1,224,856],8))
    C=model['circuit']; rr,*xs=ring(','.join(name for name,w in C.inputs),GF(P))
    values=[];weights=[]
    for op,*args in C.nodes:
        if op=='c': w=0; val=rr(args[0])
        elif op=='x':
            w=C.inputs[args[0]][1]
            val=rr.zero if args[0]==1 else xs[args[0]]  # exact tau=0 quotient
        else:
            a,b=args;w=weights[a] if op=='+' else weights[a]+weights[b]
            val=None if w>42 else (values[a]+values[b] if op=='+' else values[a]*values[b])
        weights.append(w);values.append(val)
    coeff={key:values[ref] for key,ref in model['coeff'].items()}
    sigma=xs[0];eta=coeff[(0,1,0)];beta=rr(model['faces'][1][(5,0)]);x3=rr(856)
    RW=values[model['residual'][(3,1)]]
    require(RW==rr(mod(cc))*beta*eta*sigma**2,'FULL reduced low row, arbitrary P-kernel parameters')
    candidates=[values[ref] for mon,ref in model['residual'].items()
                if weights[ref]==42 and values[ref] and values[ref].get(tuple([3]+[0]*(len(xs)-1)),0)]
    require(bool(candidates),'third source obstruction was not omitted')
    R3=candidates[0]
    lead=R3.get(tuple([3]+[0]*(len(xs)-1)))
    R3=R3*rr(mod(pole))*x3/rr(lead)
    Phi,rem=(R3-rr(mod(pole))*x3*sigma**3).div(eta)
    require(rem==0,'third source residual exactly sigma^3 plus eta*Phi')
    ep=[i for i,(_,w) in enumerate(C.inputs) if w%5!=0]
    require(all(all(e[i]==0 for i in ep) for e in Phi),'Phi contains ONLY 5-divisible kernel inputs')
    certificate=sigma**2*R3/(rr(mod(pole))*x3)-Phi*RW/(rr(mod(pole*cc))*x3*beta)
    require(certificate==sigma**5,'exact QUINTIC ideal membership, no Groebner basis')
    print('PASS modular exact certificate: sigma^5 = two retained residual multiples',flush=True)


def controls():
    r,v=s.symbols('r v')
    J=lambda f,g:s.expand(s.diff(f,r)*s.diff(g,v)-s.diff(f,v)*s.diff(g,r))
    f=r+v**3
    require(J(f,v+f*f)==1,'triangular automorphism control')
    require(J(f*f,f**3)==0,'zero-Jacobian composition control')
    a,b=r*r*v*(v+1)**3,r*v*(v+1)
    require(J(a,b)==s.expand(a),'Abhyankar full differentiation control')
    # Characteristic-zero generic algebra identity for the certificate.
    eta,sigma,x,y,A,C,Phi=s.symbols('eta sigma x y A C Phi',nonzero=True)
    RW=C*y*eta*sigma**2;R3=A*x*sigma**3+eta*Phi
    require(s.cancel(sigma**2*R3/(A*x)-Phi*RW/(A*C*x*y)-sigma**5)==0,
            'characteristic-zero quintic certificate identity')


def main():
    start=perf_counter()
    f1,g1,g2,pole,cc=constants()
    semigroup_checks();jet_checks();certificate_check(cc,pole);controls()
    elapsed=perf_counter()-start
    require(elapsed<60,'60 second cap')
    print(f'PASS: {COUNT} checks in {elapsed:.3f} seconds; no Groebner basis')


if __name__=='__main__':
    main()
