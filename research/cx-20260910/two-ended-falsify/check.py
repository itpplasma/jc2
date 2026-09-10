#!/usr/bin/env python3
"""Exact controls for the finite order and trace-dual comparison.

Independent implementations of binomial expansion and monomial-ring oracles.
No bounded computation here is an all-degree JC2 proof.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import sympy as sp

counts = Counter()


def zero(expression, group):
    assert sp.cancel(sp.expand(expression)) == 0, (group, expression)
    counts[group] += 1


def power_coefficients(coefficients, exponent, limit):
    """Truncate the literal binomial sum, using dictionary convolution."""
    result = {0: sp.S.One}
    term = {0: sp.S.One}
    for k in range(1, limit // 2 + 1):
        product = {}
        for i, a in term.items():
            for j, b in coefficients.items():
                if i + j <= limit:
                    product[i + j] = product.get(i + j, 0) + a*b
        term = product
        for i, value in term.items():
            result[i] = result.get(i, 0) + sp.binomial(exponent, k)*value
    return {i: sp.expand(value) for i, value in result.items()}


def tail_polynomials(n, m, coefficients, parameters):
    result = [sp.S.Zero for _ in range(n-1)]
    for i, value in parameters.items():
        series = power_coefficients(coefficients, sp.Rational(m-i, n), m+n-1)
        for ell in range(1, n):
            result[ell-1] += value*series.get(m-i+ell, 0)
    return sp.Matrix([sp.expand(t) for t in result])


def calibration():
    a, b, c, v, t, x, y = sp.symbols('a b c v t x y')
    tails = tail_polynomials(4, 6, {2:a, 3:b, 4:c}, {0:1, 8:-sp.Rational(3,8)})
    branch = {a:-2/v**2, b:v, c:v**-4}
    for f, expected in zip(tails, [0, 0, -v**3/16]):
        zero(f.subs(branch)-expected, 'control_tails')
    W = t*t-v**-2
    A = W**2+v*t
    B = W**3+sp.Rational(3,2)*v*t*W+sp.Rational(3,8)*v*v
    zero(sp.diff(A,v)*sp.diff(B,t)-sp.diff(A,t)*sp.diff(B,v)+3*v*v/4,
         'control_bracket')
    # Multiplication in the derivative quotient is an independent norm oracle.
    # SymPy 1.14's resultant call gives the wrong orientation on this input.
    f=sp.Poly(sp.diff(A,t),t)
    g=sp.diff(B,t)
    matrix=sp.Matrix([[sp.Poly(sp.rem(g*t**j,f.as_expr(),t),t).nth(i)
                       for j in range(f.degree())] for i in range(f.degree())])
    zero(f.LC()**sp.degree(g,t)*matrix.det()-1728*v**5,'control_resultant')
    J = tails.jacobian((a,b,c))
    delta = sp.factor(J.det().subs(branch))
    zero(delta-sp.Rational(27,1024)*v**5, 'control_tail_jacobian')
    transverse = tails[:2,0].jacobian((a,c)).det().subs(branch)
    zero(transverse-sp.Rational(9,64)*v**3, 'control_transverse_minor')
    zero(delta+transverse*sp.diff(-v**3/16,v), 'control_ramification_split')
    H=x*y*y+2*y
    P=H**2+x*y+1
    Q=H**3+sp.Rational(3,2)*(x*y+1)*H+sp.Rational(3,8)*x
    zero(A.subs(t,v*y+1/v)-P.subs(x,v*v), 'marked_descent')
    zero(B.subs(t,v*y+1/v)-Q.subs(x,v*v), 'marked_descent')
    zero(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)+3*x/8,
         'marked_descent')
    Ai=t**4+t
    Bi=t**6+sp.Rational(3,2)*t**3+sp.Rational(3,8)
    zero(4*Ai*sp.diff(Bi,t)-6*sp.diff(Ai,t)*Bi+sp.Rational(9,4),
         'infinity_symbol')
    assert sp.gcd(Ai,sp.diff(Ai,t)) == 1
    counts['infinity_symbol'] += 1


def quotient_equations():
    # Full character-compatible quartic parameters; no claim of a branch.
    a,b,c,sigma,X,eta=sp.symbols('a b c sigma X eta')
    nu2,nu4,nu6,nu8=sp.symbols('nu2 nu4 nu6 nu8')
    parameters={0:1,2:nu2,4:nu4,6:nu6,8:nu8}
    tails=tail_polynomials(4,6,{2:a,3:b,4:c},parameters)
    U2,U3,U4=sp.symbols('U2 U3 U4')
    us=[a,b,c]; Us=[U2,U3,U4]
    subs=dict(zip(us,[U2/sigma**2,U3/sigma**3,U4/sigma**4]))
    F=sp.Matrix([sp.expand(sigma**(6+ell)*tails[ell-1].subs(subs)
                          -(eta*sigma**10 if ell==3 else 0))
                 for ell in range(1,4)])
    G=[]
    for f in F:
        converted=0
        for (exponent,), coefficient in sp.Poly(f,sigma).terms():
            assert exponent % 2 == 0
            converted += coefficient*X**(exponent//2)
        G.append(converted)
    for f,g in zip(F,G):
        zero(f-g.subs(X,sigma**2),'quotient_tail_equations')
    # Check the entrywise chain rule, not a resultant weight argument.
    original=tails.jacobian(us)
    transformed=sp.Matrix(G).jacobian(Us).subs(X,sigma**2)
    for ell in range(1,4):
        for j in range(2,5):
            zero(transformed[ell-1,j-2]
                 -sigma**(6+ell-j)*original[ell-1,j-2].subs(subs),
                 'quotient_tail_chain_rule')


def membership_table(generators, limit):
    possible=[False]*(limit+1)
    possible[0]=True
    for i in range(1,limit+1):
        possible[i]=any(i>=g and possible[i-g] for g in generators)
    return possible


def trace_lattice_models():
    # Normal, singular Gorenstein, and singular non-Gorenstein orders.
    # An independent additive-semigroup oracle determines index and conductor.
    x,X,U,V,C=sp.symbols('x X U V C')
    control_equations=tail_polynomials(4,6,{2:U,3:V,4:C},
                                      {0:1,8:-sp.Rational(3,8)*X**4})
    control_equations[2]+=X**5/16
    models=[
        ('normal_with_intersection',1,[0],[1], U*(U-X**5),[U],{U:0},5),
        ('cusp',3,[0,4,8],[3,4], U**3-X**4,[U],{U:x**4},8),
        ('cusp_with_intersection',3,[0,4,8],[3,4],
         (U**3-X**4)*(U**3-2*X**4),[U],{U:x**4},20),
        ('non_gorenstein_order',3,[0,4,5],[3,4,5],
         [U**2-X*V,U*V-X**3],[U,V],{U:x**4,V:x**5},8),
        ('full_scalar_tail_control',3,[0,2,4],[2,3],
         list(control_equations),[U,V,C],{U:-2*x**2,V:x**5,C:x**4},25),
    ]
    evidence=[]
    for name,L,basis,generators,relations,variables,branch,N in models:
        if not isinstance(relations,list):
            relations=[relations]
        determinant=sp.Matrix(relations).jacobian(variables).det()
        delta=sp.factor(determinant.subs(branch).subs(X,x**L))
        assert sp.Poly(delta,x).monoms()==[(N,)]
        possible=membership_table(generators,150)
        assert all(possible[100:])
        holes=[i for i,ok in enumerate(possible[:100]) if not ok]
        index=len(holes)
        conductor=max(holes,default=-1)+1
        gram=sp.Matrix([[L*X**((a+b)//L) if (a+b)%L==0 else 0
                         for b in basis] for a in basis])
        disc=sp.factor(gram.det())
        disc_order=sp.Poly(disc,X).degree()
        assert disc_order==L-1+2*index
        # Compute multiplication by delta from exponents, then the trace-dual
        # image lattice. Its entries must be polynomial in the base X.
        coefficient=sp.Poly(delta,x).LC()
        matrix=sp.zeros(L)
        for j,exponent in enumerate(basis):
            target=exponent+N
            i=next(i for i,k in enumerate(basis) if (target-k)%L==0)
            matrix[i,j]=coefficient*X**((target-basis[i])//L)
        dual_image=matrix*gram.inv()
        for entry in dual_image:
            assert sp.cancel(entry).is_polynomial(X)
        defect=sp.Poly(sp.cancel(dual_image.det()),X).degree()
        assert N==L-1+2*index+defect
        assert N>=L-1+conductor
        for k in range(N-L+1,N-L+1+L):
            assert possible[k]
        counts['trace_lattice_models']+=1
        evidence.append(dict(model=name,L=L,determinant=str(delta),N=N,
                             index=index,conductor=conductor,
                             trace_dual_quotient_length=defect))
    return evidence


if __name__=='__main__':
    calibration()
    quotient_equations()
    models=trace_lattice_models()
    print(json.dumps({'status':'PASS','groups':dict(counts),'models':models,
                      'sympy_version':sp.__version__,
                      'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      'scope':'Exact control identities and five finite-order models; not independent review or JC2.'},
                     indent=2,sort_keys=True))
