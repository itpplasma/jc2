#!/usr/bin/env python3
"""Exact necessary-locus elimination; no finite-degree inference.

Default: regenerate four saturated ideals and verify eliminant membership
with Singular over Q. Each external computation has a 115 second limit.
Optional --certificate-dir: independently multiply previously generated
Singular lift certificates using Python integer polynomial arithmetic.
Large temporary scripts/certificates belong in /tmp, never in this directory.
"""
import argparse
from fractions import Fraction
from math import lcm
from pathlib import Path
import re
import subprocess
import tempfile

import sympy as sp

x, a, b, c, d, theta, rr, zz = sp.symbols("x a b c d theta rr zz")
VARS = (a, b, theta, zz, rr)
NAMES = tuple(map(str, VARS))


def polynomial(expr):
    return sp.Poly(sp.together(expr).as_numer_denom()[0], *VARS)


def specification():
    rho = x**5*(x-3)
    e = x**4+a*x**3+b*x**2+c*x+d
    v = -x-a-sp.Rational(3, 2)
    f = sp.Poly(sp.cancel((sp.diff(rho,x)*e**2/2-rho*e*sp.diff(e,x)
                          -theta*rho*e-rho**2*v)/x**4), x)
    assert all(f.nth(i) == 0 for i in (9, 8, 7))
    csol = sp.solve(f.nth(6), c)[0]
    dsol = sp.solve(f.nth(5).subs(c, csol), d)[0]
    assert sp.expand(csol-(-3*a*a/2-a*b-9*a-3*b-sp.Rational(27,2)+theta)) == 0
    assert sp.expand(dsol-(3*a**3/2+a*a*b+9*a*a+3*a*b+27*a/2
                            -(a+3)*theta/2-b*b/2)) == 0
    f = sp.Poly(sp.expand(f.as_expr().subs({c:csol,d:dsol})), x)
    assert f.degree() <= 4
    f0,f1,f2,f3,f4 = [f.nth(i) for i in range(5)]
    j = rr*theta**2
    branches = {
        "cubic": ([f4,f3-j/3,f2+3*j/2,f1], theta),
        "quadratic": ([f4,f3,2*f2**2+3*j*f2+j*f1,f1*f2+j*f0],theta*f2),
        "linear": ([f4,f3,f2,f1**3-j*f0*(f0+3*f1)],theta*f1),
        "constant": ([f4,f3,f2,f1],theta*f0),
    }
    ideals = {}
    for name,(eq,sat) in branches.items():
        # Numerator saturation changes q only by a nonzero rational scalar.
        ideals[name] = [polynomial(t) for t in eq]+[polynomial(zz*polynomial(sat).as_expr()-1)]
    quadratic_coeffs = [
        692016951138524282880, 9115650629997463351296,
        48039400423788355814400, 129015530378919993800448,
        185872914845054591583168, 139076570064254995261584,
        49611596213358857022764, 7778525678830125727421,
        405410316534687029514, 24449928122029500, 25540540769129400,
    ]
    elim = {
        "cubic": (13689*rr**3+1201605*rr**2-1313525*rr+360375)
                 *(22815*rr**3+1007386*rr**2+356724*rr+40824),
        "quadratic": sum(q*rr**(10-i) for i,q in enumerate(quadratic_coeffs)),
        "linear": (144*rr+343)*(57600000000*rr**4+232184320000*rr**3
                         +218247837456*rr**2+5083659144*rr+387420489),
        "constant": sp.Integer(1),
    }
    assert all(q > 0 for q in quadratic_coeffs)
    assert all(q > 0 for q in sp.Poly(elim["linear"],rr).all_coeffs())
    assert sp.Integer(360375)-sp.Rational(1313525,4) == sp.Rational(127975,4) > 0
    return ideals, elim


def singular_membership(name, generators, target, directory):
    fmt = lambda p: str(sp.expand(p)).replace("**", "^")
    source = "ring r=0,(a,b,theta,zz,rr),dp;\nideal I="
    source += ",".join(fmt(p.as_expr()) for p in generators)+";\n"
    source += "option(redSB);\nideal G=std(I);\npoly target="+fmt(target)+";\n"
    source += 'print("REMAINDER");\nprint(reduce(target,G));\nquit;\n'
    script = directory/(name+".sing")
    script.write_text(source)
    cp = subprocess.run(["Singular","-q",str(script)],capture_output=True,
                        text=True,timeout=115,check=True)
    (directory/(name+".log")).write_text(cp.stdout+cp.stderr)
    assert cp.stdout.strip() == "REMAINDER\n0", (name,cp.stdout[:1000],cp.stderr[:1000])
    print("PASS:",name,"eliminant belongs to exact saturated ideal",flush=True)


def parse_sparse(text):
    """Parse Singular's flat polynomial serialization independently of SymPy."""
    result = {}
    for term in re.findall(r"[+-]?[^+-]+",text.replace("\n","").replace(" ","")):
        sign = -1 if term.startswith("-") else 1
        factors = term.lstrip("+-").split("*")
        coeff = Fraction(sign)
        monomial = [0]*len(NAMES)
        for fac in factors:
            base, _, exp = fac.partition("^")
            if base in NAMES:
                monomial[NAMES.index(base)] += int(exp) if exp else 1
            else:
                coeff *= Fraction(fac)
        key = tuple(monomial)
        result[key] = result.get(key,Fraction(0))+coeff
    return {m:c for m,c in result.items() if c}


def check_certificate(name,generators,target,directory):
    entries = (directory/(name+"-ratio-certificate.txt")).read_text().strip().split(",")
    assert len(entries) == len(generators)
    columns = [parse_sparse(t) for t in entries]
    common = lcm(*(c.denominator for p in columns for c in p.values()))
    result = {}
    for column,g in zip(columns,generators):
        for mon,coef in column.items():
            coef_int = coef.numerator*(common//coef.denominator)
            for gm,gc in g.terms():
                key = tuple(u+v for u,v in zip(mon,gm))
                result[key] = result.get(key,0)+coef_int*int(gc)
    for mon,coef in sp.Poly(target,*VARS).terms():
        result[mon] = result.get(mon,0)-common*int(coef)
    assert not any(result.values()), name
    print("PASS:",name,"explicit lift identity checked with integer arithmetic",flush=True)


def behavioral_controls():
    # The positive oracle is an actual independent Keller pair.
    s,t=sp.symbols("s t")
    P,Q=s+t,s-t
    kap=sp.det(sp.Matrix([[sp.diff(P,s),sp.diff(P,t)],[sp.diff(Q,s),sp.diff(Q,t)]]))
    U=3*P*sp.diff(Q,t)-2*Q*sp.diff(P,t)
    V=-(3*P*sp.diff(Q,s)-2*Q*sp.diff(P,s))
    DX=sp.Matrix([U,V]).jacobian([s,t])
    assert kap == -2 and DX.det() == 6*kap**2 == 24
    assert sp.expand(U*sp.diff(P,s)+V*sp.diff(P,t)-3*kap*P) == 0
    assert sp.expand(U*sp.diff(Q,s)+V*sp.diff(Q,t)-2*kap*Q) == 0
    C,E,F=sp.Integer(1),5*s,s
    N=sp.diff(C,s)*E**2/2-C*E*sp.diff(E,s)-5*kap*C*E-C*C*F
    assert N == 24*s and sp.diff(N,s)/C == DX.det()
    mutated=sp.Matrix([U,-2*s-5*t]).jacobian([s,t])
    assert mutated.trace() == DX.trace() and mutated.det() == 23 != 24
    # Direct coefficient extraction checks the R6 repair on formal parameters.
    r,S,L,b4,b5,b6=sp.symbols("r S L b4 b5 b6")
    B=[r**4,8*r**3*S,8*r*r*S*S+sp.Rational(2,3)*r*L,
       -sp.Rational(4,3)*S*(12*r*S*S-L),b4,b5,b6]
    A=[r**6,12*r**5*S,36*r**4*S*S+r**3*L]
    A += [sp.Rational(3,2)*r*r*B[3]+16*r**3*S**3+4*r*r*S*L]
    A += [sp.Rational(3,2)*r*r*b4+6*r*S*B[3]
          +4*S*S*(6*r*r*S*S-r*L)+L*L/6]
    A += [sp.Rational(3,2)*r*r*b5+6*r*S*b4]
    B3row=sum(B[i]*B[j]*B[6-i-j] for i in range(7) for j in range(7-i))
    A2row=sum(A[i]*A[6-i] for i in range(1,6))
    solved=sp.cancel((B3row-A2row)/(2*A[0]))
    repaired=(-L**3/(54*r**3)+4*L*L*S*S/(3*r*r)-24*L*S**4/r+128*S**6
              +b4*(L/(2*r)-6*S*S)+6*r*S*b5+sp.Rational(3,2)*r*r*b6)
    assert sp.cancel(solved-repaired) == 0
    # Same historical quartic, all eta: two necessary coefficients are coprime.
    eta=sp.symbols("eta")
    e=(x+2)**4+1+sp.Rational(19,486)*eta*x*(x-3)*(2*x+3)
    rho=x**5*(x-3)
    v=-x-sp.expand(e).coeff(x,3)-sp.Rational(3,2)
    f=sp.Poly(sp.cancel((sp.diff(rho,x)*e**2/2-rho*e*sp.diff(e,x)
                    +sp.Rational(5,9)*eta*rho*e-rho*rho*v)/x**4),x)
    assert sp.expand(f.nth(6)-(182*eta+25785)/54) == 0
    assert sp.expand(f.nth(5)-(19*eta**2-30420*eta+9815256)/8748) == 0
    assert sp.degree(sp.gcd(f.nth(6),f.nth(5)),eta) == 0
    print("PASS: positive Keller control, determinant mutation, corrected R6, prefix falsifier",flush=True)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--certificate-dir",type=Path)
    parser.add_argument("--branch",choices=("cubic","quadratic","linear","constant"))
    args=parser.parse_args()
    behavioral_controls()
    ideals,eliminants=specification()
    names=[args.branch] if args.branch else list(ideals)
    if args.certificate_dir:
        for name in names:
            check_certificate(name,ideals[name],eliminants[name],args.certificate_dir)
    else:
        directory=Path(tempfile.mkdtemp(prefix="jc2-quintic-spectrum-"))
        print("Scratch:",directory,flush=True)
        for name in names:
            singular_membership(name,ideals[name],eliminants[name],directory)
    if args.branch:
        print("PASS: selected exact oracle; full conclusion requires all four branches")
    else:
        print("PASS: eliminants exclude 0 < hk/(h+k)^2 <= 1/4; AUTHOR-LEVEL source reduction")
