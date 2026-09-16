#!/usr/bin/env python3
"""Exact C0 review of X1's sparse P family, with no terminal JC2 claim.

The unbounded-Q theorem is proved in review-native-chain-extension.md.
Finite arithmetic here replays both X1 certificates on ALL 2125 Q columns,
independently of its elimination implementation, and checks recurrence,
parameter-fibre and nilpotent controls. No numerical solving is used.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import platform
import sympy as s

x,y,lam,mu,kap,eps=s.symbols('x y lam mu kap eps')
checks=[]

def check(name, condition):
    checks.append({'name':name,'pass':bool(condition)})
    if not condition:
        raise AssertionError(name)

def add(A,B):
    out=dict(A)
    for p,c in B.items():
        out[p]=out.get(p,F(0))+c
    return {p:c for p,c in out.items() if c}

def mul(A,B):
    out={}
    for a,c in A.items():
        for b,d in B.items():
            p=tuple(i+j for i,j in zip(a,b))
            out[p]=out.get(p,F(0))+c*d
    return {p:c for p,c in out.items() if c}

def mon(c, l=0, m=0):
    return {(l,m):F(c)} if c else {}

def row_column(a,b,i,j):
    """Coefficient of q_ij in E_ab from manual native monomial products."""
    out={}
    for A,B,c in [(1,0,mon(1)),(16,56,mon(1,1,0)),(8,20,mon(1,0,1))]:
        if (A+i-1,B+j-1)==(a,b):
            out=add(out,mul(mon(A*j-B*i),c))
    return out

def expression(p):
    return sum(s.Rational(c.numerator,c.denominator)*lam**i*mu**j for (i,j),c in p.items())

def main():
    cert1=[((30,112),mon(1)),((15,56),mon(F(-24,19),1)),
           ((8,36),mon(F(3264,703),1,1)),((1,16),mon(F(-22272,703),1,2)),
           ((0,0),mon(F(384,19),2))]
    cert2=[((28,80),mon(1)),((21,60),mon(F(-68,61),0,1)),
           ((14,40),mon(F(3264,2501),0,2)),((13,24),mon(F(328,25),1)),
           ((7,20),mon(F(-4352,2501),0,3)),((6,4),mon(F(233088,1525),1,1)),
           ((0,0),mon(F(34816,2501),0,4))]
    for number,certificate in enumerate((cert1,cert2),1):
        for i in range(25):
            for j in range(85):
                total={}
                for (a,b),weight in certificate:
                    total=add(total,mul(weight,row_column(a,b,i,j)))
                check(f'certificate {number} native column {i},{j}',not total)
        const={}
        for (a,b),weight in certificate:
            if (a,b)==(0,0): const=add(const,mul(mon(-1),weight))
        expected=mon(F(-384,19),2) if number==1 else mon(F(-34816,2501),0,4)
        check(f'certificate {number} exact constant',const==expected)
        # Evaluator 2: obtain every participating coefficient by symbolic
        # differentiation of the complete union of native predecessor terms.
        support={(a,b+1) for (a,b),_ in certificate}
        support|={(a-15,b-55) for (a,b),_ in certificate}
        support|={(a-7,b-19) for (a,b),_ in certificate}
        support=sorted((i,j) for i,j in support if 0<=i<=24 and 0<=j<=84)
        cs=s.symbols(f'c0:{len(support)}')
        Q=sum(c*x**i*y**j for c,(i,j) in zip(cs,support))
        P=x+lam*x**16*y**56+mu*x**8*y**20
        J=s.Poly(s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x)-1),x,y)
        combo=s.expand(sum(expression(weight)*J.nth(a,b) for (a,b),weight in certificate))
        check(f'certificate {number} independent symbolic derivative',s.expand(combo-expression(expected))==0)
    # Verify the general native row formula using symbolic source exponents.
    P=x+lam*x**16*y**56+mu*x**8*y**20
    for i,j in [(0,1),(3,5),(15,57),(7,21),(30,113),(28,81)]:
        term=x**i*y**j
        direct=s.expand(s.diff(P,x)*s.diff(term,y)-s.diff(P,y)*s.diff(term,x))
        expected=(j*x**i*y**(j-1)
                  +lam*(16*j-56*i)*x**(i+15)*y**(j+55)
                  +mu*(8*j-20*i)*x**(i+7)*y**(j+19))
        check(f'monomial derivative recurrence {i},{j}',s.expand(direct-expected)==0)
    check('increments independent',15*20-7*56==-92)
    check('homogeneous boundary excluded by residue class',s.igcd(56,20)==4)
    # Source-residue recurrence computed afresh, with only the two earlier
    # coefficients used. This is a finite regression of the inductive proof.
    maxn=6
    maxj=56*maxn+1
    maxi=15*maxn
    coefficients={}
    for j in range(1,maxj+1,4):
        for i in range(maxi+1):
            c=(s.Integer(i==0 and j==1)
               -lam*(16*j-56*(i+1))*coefficients.get((i-15,j-56),0)
               -mu*(8*j-20*(i+1))*coefficients.get((i-7,j-20),0))/j
            if c!=0: coefficients[i,j]=s.expand(c)
    for n in range(maxn+1):
        cv=(-lam)**n*s.prod(s.Rational(16+56*r,57+56*r) for r in range(n))
        cw=(-mu)**n*s.prod(s.Rational(8+20*r,21+20*r) for r in range(n))
        check(f'lambda chain n={n}',s.expand(coefficients.get((15*n,56*n+1),0)-cv)==0)
        check(f'mu chain n={n}',s.expand(coefficients.get((7*n,20*n+1),0)-cw)==0)
    # Integer cone membership independent of the recursive dictionary.
    for (i,j),c in coefficients.items():
        N=j-1
        # i=15r+7s, N=56r+20s, determinant -92.
        rnum=7*N-20*i
        snum=56*i-15*N
        check(f'source cone {i},{j}',rnum>=0 and snum>=0 and rnum%92==0 and snum%92==0)
    # Finite nilpotent completion is a genuine all-ring countercontrol.
    Pnil=x+eps*x**16*y**56
    Qnil=y-s.Rational(16,57)*eps*x**15*y**57
    Jnil=s.expand(s.diff(Pnil,x)*s.diff(Qnil,y)-s.diff(Pnil,y)*s.diff(Qnil,x))
    check('nilpotent Jacobian before reduction',s.expand(Jnil-1+s.Rational(384,19)*eps**2*x**30*y**112)==0)
    check('nilpotent Jacobian equals one mod eps squared',s.rem(Jnil-1,eps**2,eps)==0)
    check('nilpotent lambda remains nonzero',s.rem(eps,eps**2,eps)==eps)
    # Four inverse identities in the surviving family, with nonunit symbolic
    # kappa interpreted in Q(kappa), i.e. kappa is required nonzero.
    r,ss=s.symbols('r s')
    g=x**5+2*x+3
    Q=kap*y+g
    g1=r;g2=(ss-g.subs(x,r))/kap
    check('survivor left inverse x',g1.subs({r:x,ss:Q},simultaneous=True)==x)
    check('survivor left inverse y',s.cancel(g2.subs({r:x,ss:Q},simultaneous=True)-y)==0)
    check('survivor right inverse P',g1==r)
    check('survivor right inverse Q',s.cancel(Q.subs({x:g1,y:g2},simultaneous=True)-ss)==0)
    out={'source_commit':'d0ee708e578ef963c3f1d3625a84df4c7a64df63',
         'source_path':'r14/x1-exact-constructor/certificates/002-native-degree72-exclusion.md',
         'passed':len(checks),'failed':0,'certificate_columns_per_identity':2125,
         'symbolic_chain_depth_tested':maxn,'unbounded_proof':'review-native-chain-extension.md, not the finite checks',
         'scope':'fixed two-parameter native P family; no degree bound on Q in paper proof',
         'universal_JC2':False,'counterexample_found':False,
         'python':platform.python_version(),'sympy':s.__version__,
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':main()
