#!/usr/bin/env python3
"""Exact controls for polynomial transport rigidity; not independent proof review."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sympy as sp

T, S, Z, R, W = sp.symbols('t s z r w')
CHECKS: list[str] = []


def zero(expr, name: str) -> None:
    vals = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    if any(sp.cancel(sp.expand(v)) != 0 for v in vals):
        raise AssertionError(name + ': ' + str(expr))
    CHECKS.append(name)


def truth(value: bool, name: str) -> None:
    if not value:
        raise AssertionError(name)
    CHECKS.append(name)


def jac(p, q):
    return sp.expand(sp.diff(p,T)*sp.diff(q,S)-sp.diff(p,S)*sp.diff(q,T))


def horizontal(p, f):
    return sp.cancel(sp.diff(f,T)-sp.diff(p,T)*sp.diff(f,S)/sp.diff(p,S))


def valuation(f, h):
    n,d = map(lambda x: sp.Poly(x,T,S,domain=sp.QQ), sp.fraction(sp.cancel(f)))
    hp=sp.Poly(h,T,S,domain=sp.QQ)
    def mult(poly):
        k=0
        while not poly.is_zero:
            q,r=sp.div(poly,hp)
            if not r.is_zero: return k
            poly=q; k+=1
        raise AssertionError('Valuation requested for zero')
    return mult(n)-mult(d)


def domain_equations(m: int, cap: int, depth: int):
    """Independent Laurent coefficient matrix, not a test using membership as oracle."""
    mons=[T**a*S**b for a in range(cap+1) for b in range(cap+1-a)]
    labels={}; columns=[]
    for mon in mons:
        f=mon; col={}
        for j in range(1,depth+1):
            f=sp.expand(sp.diff(f,T)-sp.diff(f,S)/(m*S**(m-1)))
            for term in sp.Add.make_args(f):
                powers=term.as_powers_dict(); se=int(powers.get(S,0)); te=int(powers.get(T,0))
                if se<0:
                    key=(j,te,se); labels.setdefault(key,len(labels))
                    coeff=sp.cancel(term/(T**te*S**se))
                    col[key]=col.get(key,0)+coeff
        columns.append(col)
    matrix=sp.zeros(len(labels),len(mons))
    for k,col in enumerate(columns):
        for key,coeff in col.items(): matrix[labels[key],k]=coeff
    return matrix,mons


def run():
    CHECKS.clear()
    # Direct symmetric divided differences versus the power-sum formula (2.5).
    roots=[S,S+2,S+5,S+9]
    for n in (1,2,4):
        rr=roots[:n]
        for k in range(1,6):
            direct=2*sum(sp.cancel((x**k-y**k)/(x-y)) for i,x in enumerate(rr) for y in rr[i+1:])
            ps=lambda j: sum(x**j for x in rr)
            trace=sum(ps(k-1-j)*ps(j) for j in range(k))-k*ps(k-1)
            zero(direct-trace,f'power-sum logarithmic discriminant n={n},degree={k}')

    # Actual invariant critical polynomial with a nonlinear b, not just a translation.
    u=T**2+T
    c=sp.expand((S-u)*(S-u-2)*(S-u-5))
    b=sp.diff(u,T)+c*(S+T)
    Vc=sp.expand(sp.diff(c,T)+b*sp.diff(c,S))
    zero(sp.rem(Vc,c,S),'entire reduced critical curve is invariant')
    disc=sp.discriminant(c,S)
    zero(sp.diff(disc,T),'critical discriminant remains constant')
    truth(disc!=0,'critical discriminant is a nonzero unit')
    # Nonisotrivial critical roots require a t-pole in their horizontal motion.
    c_bad=S**2-T
    zero(sp.diff(c_bad,T)+S/(2*T)*sp.diff(c_bad,S)-c_bad/T,
         'ramified critical roots have a rational, not polynomial, tangent lift')
    truth(sp.degree(sp.discriminant(c_bad,S),T)==1,'moving branch discriminant is nonconstant')

    # Full parametrization of all regularizing drifts, including repeated critical points.
    for n in (2,3,5):
        u=T**2+T; v=3*T+2; w=S-u
        P=sp.expand(w**n+v)
        drift=3+(Z-v)*(T+Z**2)
        lift=sp.diff(u,T)+w*(T+P**2)/n
        zero(sp.diff(P,T)+lift*sp.diff(P,S)-drift.subs(Z,P),
             f'all-degree drift parametrization power n={n}')
        zero(sp.cancel(w**n/(n*w**(n-1)))-w/n,
             f'repeated critical multiplicity quotient n={n}')
        zero(drift.subs(Z,v)-3,f'critical-value drift requirement n={n}')
    u=T**2+T; v=3*T+2; w=S-u
    P=sp.expand(w**3-3*w+v)
    quotient=sp.cancel(((W**3-3*W)**2-4)/(3*W**2-3))
    zero(quotient-(W**2-1)*(W**2-4)/3,'two-critical-value quotient')
    drift=3+((Z-v)**2-4)*(T+Z**2)
    lift=sp.diff(u,T)+quotient.subs(W,w)*(T+P**2)
    zero(sp.diff(P,T)+lift*sp.diff(P,S)-drift.subs(Z,P),'two-critical-value drift identity')
    zero((drift.subs(Z,v+2)-3)+(drift.subs(Z,v-2)-3),'both critical values follow base drift')

    # Three actual translated-cover Keller families and all inverse compositions.
    for m in (2,3,5):
        u=T**2-T; v=3*T+2
        p=lambda x: x**m+x
        z=S-u
        P=sp.expand(p(z)+v)
        Q=sp.expand(sp.Rational(2,3)*z+P**2-P)
        zero(jac(P,Q)-2,f'translated family Jacobian m={m}')
        zero(sp.diff(P,T)+sp.diff(u,T)*sp.diff(P,S)-3,f'polynomial drift identity m={m}')
        wi=sp.Rational(3,2)*(W-(R**2-R))
        ti=(R-2-p(wi))/3
        si=wi+(ti**2-ti)
        # Avoid enormous expansions: the independent source/target normal-form identities suffice
        # and the smallest example also expands the original pair literally.
        zero(sp.expand(wi.subs({R:P,W:Q},simultaneous=True)-z),f'inverse recovers w m={m}')
        zero(sp.expand((R-2-p(Z))/3).subs({R:P,Z:z},simultaneous=True)-T,
             f'inverse recovers t m={m}')
        zero(z+u-S,f'inverse recovers s m={m}')
        zero(3*ti+2+p(wi)-R,f'forward first target m={m}')
        zero(sp.Rational(2,3)*wi+R**2-R-W,f'forward second target m={m}')
        if m==2:
            zero(P.subs({T:ti,S:si},simultaneous=True)-R,'literal forward P composition')
            zero(Q.subs({T:ti,S:si},simultaneous=True)-W,'literal forward Q composition')
            zero(ti.subs({R:P,W:Q},simultaneous=True)-T,'literal inverse t composition')
            zero(si.subs({R:P,W:Q},simultaneous=True)-S,'literal inverse s composition')

    # The preceding moving-cover automorphism, exact no-polynomial-drift obstruction.
    Q=T+S**2; P=S+Q**2
    zero(jac(P,Q)+1,'moving-source automorphism Jacobian')
    si=R-W**2; ti=W-si**2
    zero(P.subs({T:ti,S:si},simultaneous=True)-R,'moving example forward P')
    zero(Q.subs({T:ti,S:si},simultaneous=True)-W,'moving example forward Q')
    zero(si.subs({R:P,W:Q},simultaneous=True)-S,'moving example inverse s')
    zero(ti.subs({R:P,W:Q},simultaneous=True)-T,'moving example inverse t')
    H=sp.diff(P,S)
    zero(sp.discriminant(H,S)+1024*T**3+432,'moving example complete critical discriminant')
    zero(sp.diff(P,S)-4*S*Q-1,'Keller coprimality certificate on every polar point')
    cur=S
    for n in range(1,5):
        cur=horizontal(P,cur)
        truth(valuation(cur,H)==1-2*n,f'exact polar multiplicity for iterated moving lift n={n}')
    L=sp.integrate(H*Q,S)
    k=-1
    err=sp.cancel(horizontal(P,L)+k*S)
    zero(sp.diff(err,S),'action integration constant depends only on t')
    L=sp.expand(L-sp.integrate(err,T))
    zero(horizontal(P,L)+k*S,'actual action primitive first derivative is polynomial')
    zero(horizontal(P,horizontal(P,L))-k*sp.diff(P,T)/H,'actual primitive second derivative pole')
    truth(valuation(horizontal(P,horizontal(P,L)),H)==-1,'actual primitive pole is not cancelled')

    # Exact all-order formulas on genuine polynomial automorphisms.
    for m in (2,3,5):
        P=T+S**m; Q=S
        zero(jac(P,Q)-1,f'calibration polynomial automorphism m={m}')
        zero(sp.diff(P,T)-1,f'constant target drift removes poles m={m}')
        cur=S; coeff=sp.Integer(1)
        for n in range(1,6):
            cur=horizontal(P,cur)
            coeff*=sp.Rational((n-1)*m-1,m)
            zero(cur-coeff*S**(1-n*m),f'all-order polar formula m={m},n={n}')
            truth(valuation(cur,S)==1-n*m,f'all-order pole valuation m={m},n={n}')
        L=sp.Rational(m,m+1)*S**(m+1)
        zero(horizontal(P,L)+S,f'action first step m={m}')
        zero(horizontal(P,horizontal(P,L))-1/(m*S**(m-1)),f'action second step m={m}')
        for N in (1,3):
            cur=S**(m*N+1)
            for n in range(1,N+1):
                cur=horizontal(P,cur)
                truth(not sp.fraction(cur)[1].has(T,S),f'finite prefix regular m={m},N={N},n={n}')
            cur=horizontal(P,cur)
            truth(valuation(cur,S)==1-m,f'next derivative fails m={m},N={N}')

    # Independently solve simultaneous derivative regularity, then compare with predicted core.
    dimensions=[]
    for m in (2,3,4):
        cap=5
        A,mons=domain_equations(m,cap,cap+2)
        expected=sum(cap-b+1 for b in range(0,cap+1,m))
        nullity=len(mons)-A.rank()
        truth(nullity==expected,f'coefficient-matrix core dimension m={m}')
        for j,mon in enumerate(mons):
            be=int(mon.as_powers_dict().get(S,0))
            if be % m ==0:
                zero(A[:,j],f'whole predicted stable basis m={m},monomial={mon}')
        dimensions.append(dict(m=m,cap=cap,depth=cap+2,basis=len(mons),nullity=nullity))

    # Composite countercontrol: no geometric-integrality premise, so the larger core survives.
    P=S**3
    zero(horizontal(P,S),'composite control derivative is zero')
    truth(sp.degree(S,S)%3!=0,'composite control s is not a polynomial in t and s^3')
    return dict(status='PASS',checks=len(CHECKS),check_names=CHECKS,core_matrix_controls=dimensions,
                independent_mathematical_review='NOT RUN',jc2_completed=False)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=ap.parse_args()
    data=run()
    args.output.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=data['status'],checks=data['checks'])))
