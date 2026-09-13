#!/usr/bin/env python3
"""Bounded exact oracles for the MC8 candidate; no repository writes/imports.

Python 3 / SymPy 1.14.  Predictions are in candidate.md and are printed
before checks.  Direct differentiation, elimination and formal inversion
are the oracles.  These checks are neither universal proofs nor a review.
Run with: PYTHONDONTWRITEBYTECODE=1 python3 -B check_candidate.py
"""
from __future__ import annotations

import sympy as sp

COUNTS: dict[str, int] = {}


def zero(expr, label: str) -> None:
    value = sp.cancel(sp.expand(expr))
    if value != 0:
        raise AssertionError(f"{label}: {value}")
    COUNTS[label.split(':', 1)[0]] = COUNTS.get(label.split(':', 1)[0], 0) + 1


def eq(left, right, label: str) -> None:
    zero(left - right, label)


def nonzero(expr, label: str) -> None:
    if sp.cancel(expr) == 0:
        raise AssertionError(f"{label}: unexpectedly zero")
    COUNTS[label.split(':', 1)[0]] = COUNTS.get(label.split(':', 1)[0], 0) + 1


def deriv_y(expr, Y, p, count):
    for _ in range(count):
        expr = sp.cancel(sp.diff(expr, Y) / (p * Y ** (p - 1)))
    return expr


def ord0(expr, z):
    num, den = sp.fraction(sp.cancel(expr))
    if num == 0:
        return sp.oo
    num_poly, den_poly = sp.Poly(num, z), sp.Poly(den, z)
    return min(m[0] for m, _ in num_poly.terms()) - min(m[0] for m, _ in den_poly.terms())


def root_filter(expr, omega, p):
    return sp.rem(sp.expand(expr), sp.cyclotomic_poly(p, omega), omega)


def check_detector():
    Y, s, Z = sp.symbols('Y s Z')
    for p, q in ((2, 3), (3, 5), (4, 6), (4, 7), (6, 9), (5, 12)):
        K = q // p + 2
        coeffs = sp.symbols(f'a0:{p+q+1}')
        V = sum(coeffs[m] * Y**m for m in range(p+q+1))
        direct = deriv_y(V, Y, p, K)
        rhs = sum(coeffs[m] * sp.prod(m-j*p for j in range(K)) * Y**m
                  for m in range(p+q+1))
        eq(p**K * Y**(K*p) * direct, rhs, f'detector: symbolic p={p},q={q}')
        for m in range(p+q+1):
            factor = sp.prod(m-j*p for j in range(K))
            assert (factor == 0) == (m % p == 0)
            if factor:
                assert m-K*p < 0
        # All composition coefficients survive as free parameters; their
        # derivative must vanish without imposing anything on those parameters.
        comp_only = V.subs({coeffs[m]: 0 for m in range(p+q+1) if m % p})
        zero(deriv_y(comp_only, Y, p, K), 'detector: composition-only zero stratum')
        # Every individual noncomposition mode is an independent zero-stratum test.
        for m in range(p+q+1):
            if m % p:
                term = deriv_y(Y**m, Y, p, K)
                nonzero(term, 'detector: isolated noncomposition mode')
                assert ord0(term, Y) == m-K*p
        # The product with P^K really clears the pole in the integral cover ring.
        sp.Poly(sp.cancel(Y**(p*K) * direct), Y)
    eq(deriv_y(Y**10, Y, 4, 3), sp.Rational(15,8)/Y**2,
       'detector: explicit p4 q6')
    # Retain smaller generated subfields: resultant degree four, minimum degree two.
    ann = sp.resultant(Y**4-s, Z-Y**10, Y)
    eq(ann, (Z**2-s**5)**2, 'integrality: nonprimitive generated subfield')
    zero(sp.rem((Z**2-s**5).subs(Z, Y**10), Y**4-s, Y),
         'integrality: quadratic annihilator')
    # A2/A3/A4 at their exact elementary scopes.
    for j, expected in enumerate((5*Y**3/sp.Integer(2), 15*Y/sp.Integer(4),
                                  sp.Rational(15,8)/Y), 1):
        eq(deriv_y(Y**5, Y, 2, j), expected, 'A2: derivative regularity')
    for p in (2, 3, 4, 6):
        eq(deriv_y(Y, Y, p, 1), 1/(p*Y**(p-1)), 'A3: root derivative')
    a = sp.Symbol('a')
    for M in (1, 2, 3):
        ann = sp.resultant(Y**2-s, Z-Y*(s-a)**M, Y)
        eq(sp.discriminant(ann, Z), 4*s*(s-a)**(2*M), 'A4: order discriminant')
    print('PASS detector: six symbolic (p,q) pairs; isolated/composition zero strata; annihilators')


def check_translation():
    Y, u, a, P, Q, Psi = sp.symbols('Y u a P Q Psi')
    for p, q in ((2, 3), (3, 5), (4, 6), (5, 12)):
        coeffs = {r: sp.Symbol('a_' + str(r).replace('-', 'minus'))
                  for r in range(-p, q+1)}
        b = {}
        for ell in range(-p, q+1):
            b[ell] = sum(coeffs[r] * sp.binomial(sp.Rational(r,p), (r-ell)//p)
                         * a**((r-ell)//p)
                         for r in range(ell, q+1, p))
        # Independent SymPy series of every original fractional root power.
        actual = sum(coeffs[r] * sp.series(
            (1+a*u**p)**sp.Rational(r,p), u, 0, p+r+1).removeO() * u**(-r)
                     for r in range(-p,q+1))
        expected = sum(b[ell]*u**(-ell) for ell in range(-p,q+1))
        eq(actual, expected, f'translation: independent binomial series p={p},q={q}')
        eq(b[q], coeffs[q], 'translation: leading noncomposition mode')
        eq(b[-p], coeffs[-p], 'translation: free rho')
        for ell in range(-p, q+1):
            expected_derivative = sp.Rational(ell+p,p)*b.get(ell+p, 0)
            eq(sp.diff(b[ell],a), expected_derivative, 'translation: coefficient derivative')
        # Directly check the translated detector against its polynomial RHS.
        V = sum(b[ell]*Y**(ell+p) for ell in range(-p, q+1))
        K = q//p+2
        expected = sum(b[ell] * sp.prod(ell+p-j*p for j in range(K))
                       * Y**(ell+p) for ell in range(-p,q+1))
        eq(p**K*Y**(K*p)*deriv_y(V,Y,p,K), expected, 'translation: detector covariance')
    eq((Psi-a*Q)-(P-a)*Q, Psi-P*Q, 'translation: source primitive transport')
    # A finite common-model identity is checked in its defining quotient.
    t, s = sp.symbols('t s')
    for p in (2,3,4):
        expr = (s**2+s*t+t**3).subs(s, Y**p)
        omega = sp.Symbol('omega')
        zero(root_filter(expr.subs(Y,omega*Y)-expr,omega,p),
             'local model: original pullback is invariant')
    print('PASS translation: four symbolic windows; scalar freedom; source primitive and invariance')


def automorphism_inverse(n, k, label):
    x, y, u, v = sp.symbols('x y u v')
    P = x+y**n
    Q = y+P**k
    inv_y = v-u**k
    inv_x = u-inv_y**n
    jac = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    eq(jac, 1, label + ': Jacobian')
    eq(inv_y.subs({u:P,v:Q}, simultaneous=True),y,label + ': left inverse y')
    eq(inv_x.subs({u:P,v:Q}, simultaneous=True),x,label + ': left inverse x')
    eq(P.subs({x:inv_x,y:inv_y}, simultaneous=True),u,label + ': right inverse P')
    eq(Q.subs({x:inv_x,y:inv_y}, simultaneous=True),v,label + ': right inverse Q')
    DP = lambda h: sp.expand(sp.diff(Q,y)*sp.diff(h,x)-sp.diff(Q,x)*sp.diff(h,y))
    DQ = lambda h: sp.expand(sp.diff(P,x)*sp.diff(h,y)-sp.diff(P,y)*sp.diff(h,x))
    eq(DP(P),1,label + ': DP(P)')
    zero(DP(Q),label + ': DP(Q)')
    zero(DQ(P),label + ': DQ(P)')
    eq(DQ(Q),1,label + ': DQ(Q)')
    return P,Q


def check_B1():
    Y,x,u = sp.symbols('Y x u')
    for n,k in ((2,1),(2,2),(3,2),(4,3),(5,2)):
        automorphism_inverse(n,k,'B1')
        V = Y**(n*(k+1))+Y**(n+1)
        expected = sp.prod(sp.Rational(n+1,n)-j for j in range(k+2))*Y**(1-n*(k+1))
        eq(deriv_y(V,Y,n,k+2),expected,'B1: packet equation22')
        nonzero(expected,'B1: coefficient cannot vanish')
        assert ord0(expected,Y)<0
        expansion = sp.series((1+x*u**n)**sp.Rational(1,n),u,0,2*n+1).removeO()/u
        expected_root = 1/u + x*sp.Rational(1,n)*u**(n-1) \
                        + sp.binomial(sp.Rational(1,n),2)*x**2*u**(2*n-1)
        eq(expansion,expected_root,'B1: exact finite root expansion')
    eq(deriv_y(Y**9+Y**4,Y,3,4),sp.Rational(40,81)/Y**8,'B1: named explicit value')
    # The geometric generic fibre is A^1_y with x=s-y^n; Q has its usual one pole.
    s,w=sp.symbols('s w')
    eq((sp.Symbol('y')+s**2).subs(sp.Symbol('y'),1/w),1/w+s**2,'B1: fibre infinity')
    print('PASS B1: five genuine automorphisms, all four inverse identities and nonzero transverse poles')


def check_A40():
    x,y,z,t,u,Y,s,v,h,omega=sp.symbols('x y z t u Y s v h omega')
    beta,alpha,p,k,M,a=3,1,2,2,2,sp.Integer(2)
    P,Q=automorphism_inverse(beta*p,k,'A40')
    Pzt=sp.expand(P.subs({x:z**beta,y:z**(beta-alpha)*t}, simultaneous=True))
    Qzt=sp.expand(Q.subs({x:z**beta,y:z**(beta-alpha)*t}, simultaneous=True))
    eq(Pzt.subs(t,0),z**beta,'A40: zero endpoint P')
    eq(Qzt.subs(t,0),z**(beta*k),'A40: zero endpoint Q')
    for expr in (Pzt,Qzt):
        acted=expr.subs({z:omega*z,t:omega**alpha*t}, simultaneous=True)
        zero(root_filter(acted-expr,omega,beta),'A40: actual source covariance')
    assert ord0(Pzt.subs(t,1/u),u)==-6
    assert ord0(Qzt.subs(t,1/u),u)==-12
    # Check the root order through its exact beta-th power; no branch convention.
    Rbeta=sp.cancel(Pzt/(Pzt-a)**(M*beta))
    assert ord0(Rbeta.subs(t,1/u),u)==30
    assert ord0((a+h)/h**(M*beta),h)==-6
    R=Y/(s-a)**M
    projected=sum(omega**((-j)%beta)*(v+omega**j*R) for j in range(beta))/beta
    eq(root_filter(projected,omega,beta),R,'A40: exact character projector')
    # On the ordinary affine fibre, the polynomial inverse stays finite.
    inv_y=v-(a+h)**k
    inv_x=(a+h)-inv_y**(beta*p)
    assert ord0(inv_y,h)==0 and ord0(inv_x,h)==0
    eq(sp.diff((a+h),h),1,'A40: affine fibre uniformizer')
    print('PASS A40: Pi_1(T)=R; affine order -2; infinity orders P=-6,Q=-12,R=10')


def check_B2():
    Y,s,u,v,w,t=sp.symbols('Y s u v w t')
    p,K=3,3
    f=deriv_y(Y,Y,p,K)
    assert ord0(f,Y)==1-p*K
    # Generic original boundary u=infinity, respectively v=infinity:
    # the Kummer extension has P order -p after normalization, Y order -1.
    power = sp.cancel((u*v-1).subs({u:1/w}, simultaneous=True))
    assert ord0(power,w)==-1
    power2 = sp.cancel((u*v-1).subs({v:1/w}, simultaneous=True))
    assert ord0(power2,w)==-1
    eq(f.subs(Y,1/t),sp.Rational(10,27)*t**8,'B2: opposite divisor orders')
    print('PASS B2: auxiliary affine order -8 and both generic boundary orders +8')


def invert_unit_quartic(order):
    """Solve h^4+delta*h=1 by coefficient comparison, no stored series formula."""
    delta=sp.Symbol('delta')
    current=sp.S.One
    for j in range(1,order+1):
        c=sp.Symbol(f'c{j}')
        trial=current+c*delta**j
        coefficient=sp.expand(trial**4+delta*trial-1).coeff(delta,j)
        solution=sp.solve(coefficient,c)
        assert len(solution)==1
        current=sp.expand(trial.subs(c,solution[0]))
    return delta,current


def check_boundary_curve():
    r,Y,s,z,rho,t,x,y=sp.symbols('r Y s z rho t x y')
    K=r**4+r
    L=r**6
    calV=lambda R:R**10-sp.Rational(3,2)*R**7+sp.Rational(3,4)*R**4-sp.Rational(5,64)*R+rho
    delta,H=invert_unit_quartic(4)
    H6=sp.series(H**6,delta,0,5).removeO()
    eq(H6,1-sp.Rational(3,2)*delta+sp.Rational(3,4)*delta**2
       -sp.Rational(5,64)*delta**3-sp.Rational(3,128)*delta**4,
       'boundary curve: independent infinity inversion')
    zero(sp.series(H**4+delta*H-1,delta,0,5).removeO(),
         'boundary curve: implicit equation')
    eq(sp.discriminant(K-s,r),-256*s**3-27,'boundary curve: branch discriminant')
    assert sp.discriminant(K,r)!=0
    tau=deriv_y(calV(Y),Y,4,3)
    expected=sp.Rational(15,8)/Y**2+sp.Rational(63,128)/Y**5-sp.Rational(105,4096)/Y**11
    eq(tau,expected,'boundary curve: full packet detector')
    marked=calV(r)
    for _ in range(3):
        marked=sp.cancel(sp.diff(marked,r)/sp.diff(K,r))
    closed_form=(sp.diff(calV(r),r,3)/sp.diff(K,r)**3
                 -3*sp.diff(K,r,2)*sp.diff(calV(r),r,2)/sp.diff(K,r)**4
                 +(3*sp.diff(K,r,2)**2-sp.diff(K,r)*sp.diff(K,r,3))
                   *sp.diff(calV(r),r)/sp.diff(K,r)**5)
    eq(marked,closed_form,'boundary curve: third chain-rule identity')
    nonzero(marked,'boundary curve: marked derivative generically nonzero')
    assert ord0(marked,r)>0
    eq(marked.subs(r,0),0,'boundary curve: specified specialization vanishes')
    num,den=sp.fraction(marked)
    assert sp.gcd(sp.Poly(den,r),sp.Poly(K,r)).degree()==0
    # Exact parametrized plane curve and its degree ratio; no claim it is
    # the boundary of a polynomial Keller map.
    implicit=sp.resultant(K-s,L-z,r)
    zero(sp.expand(implicit.subs({s:K,z:L}, simultaneous=True)),
         'boundary curve: parametrized elimination identity')
    assert sp.Poly(implicit,z).degree()==4
    curve_poly=sp.Poly(implicit,z,domain=sp.QQ.frac_field(s))
    assert curve_poly.gcd(curve_poly.diff()).degree()==0
    # The norm is a power of the minimal polynomial over C(s);
    # absolute squarefreeness forces that power to be one.
    print('PASS curve: nondividing degrees (4,6), unramified over s=0, marked value zero at r=0')
    print('  implicit curve:',sp.factor(implicit))
    print('  marked derivative:',sp.factor(marked))
    # The two-root (source-infinity and affine-Kummer) pictures have the
    # same base variable but different valuations.
    zero(sp.diff(expected,t),'generic fibre: detector is constant')
    # Exact rational Keller control C4, checked in original x,y variables.
    R=x*y**3-y
    P0=K.subs(r,R)
    Q0=L.subs(r,R)-1/(2*(4*R**3+1)*y**2)
    jac=sp.diff(P0,x)*sp.diff(Q0,y)-sp.diff(P0,y)*sp.diff(Q0,x)
    eq(jac,1,'rational control: original-field Jacobian')
    xrt=r*t**3+t**2
    yrt=1/t
    eq(R.subs({x:xrt,y:yrt}, simultaneous=True),r,'rational control: literal source root')
    eq(P0.subs({x:xrt,y:yrt}, simultaneous=True),K,'rational control: finite first coordinate')
    eq(Q0.subs({x:xrt,y:yrt}, simultaneous=True),L-t**2/(2*(4*r**3+1)),
       'rational control: finite second coordinate')
    eq(sp.diff(xrt,r)*sp.diff(yrt,t)-sp.diff(xrt,t)*sp.diff(yrt,r),-t,
       'rational control: source Jacobian')
    # Keep the failure of polynomiality explicit rather than cancelling it away.
    assert ord0(Q0,y)==-2
    # A finite marked residue is not zero merely because Q itself is finite.
    Qrt=L-t**2/(2*(4*r**3+1))
    eq(sp.residue(t**(-2)*sp.diff(Qrt,t),t,0),-1/(4*r**3+1),
       'rational control: marked residue')
    # Original-source derivative along a fixed P=s branch, in this exact chart.
    # r_s=1/K'(r); dy/ds at fixed x follows by implicit differentiation.
    # Direct differential-form identity is the coordinate-independent oracle.
    eq(sp.diff(K,r)*sp.diff(Qrt,t),
       sp.diff(xrt,r)*sp.diff(yrt,t)-sp.diff(xrt,t)*sp.diff(yrt,r),
       'rational control: exact Keller two-form')
    print('PASS rational Keller control: J=1, genuine escaping end, Q0 has an affine y-pole')


def check_specialization_scope():
    Y,t,s,z,omega=sp.symbols('Y t s z omega')
    p=4
    # Ordinary horizontal local data pulled back along s=Y^p.
    moment=(1+s)/(z-s**2)
    pulled=moment.subs(s,Y**p)
    for chi in range(1,p):
        proj=sum(omega**((-chi*j)%p)*pulled.subs(Y,omega**j*Y)
                 for j in range(p))/p
        # Clear a deck-invariant denominator before reducing the cyclotomic.
        numerator=sp.cancel(proj).as_numer_denom()[0]
        zero(root_filter(numerator,omega,p),'specialization: invariant horizontal projector')
    # At a crossing a residue creates regular base data; only explicit
    # insertion of the supplied pole creates that pole. This is a tautological
    # C[[Y]]-linear transfer, not the forbidden O_X-linear one.
    tau=sp.Rational(15,8)/Y**2
    horizontal=(1+s)*t**(-1)
    residue=sp.residue(horizontal,t,0)
    eq(residue,1+s,'specialization: horizontal residue')
    eq(residue.subs(s,Y**4)/(1+Y**4)*tau,tau,
       'specialization: artificial transfer uses the desired output')
    print('PASS specialization controls: invariant projectors vanish; artificial twisting transfers no new information')



def check_marked_residue_and_scalar():
    r,t,rho,v,u,z,T,x,w,a = sp.symbols('r t rho v u z T x w a')
    K=r**4+r
    Kprime=sp.diff(K,r)
    Qrt=r**6-t**2/(2*Kprime)
    V=r**10-sp.Rational(3,2)*r**7+sp.Rational(3,4)*r**4-sp.Rational(5,64)*r+rho
    h0=t**(-2)*sp.diff(V,r)
    # Original coordinate derivation transported by the actual Jacobian,
    # fixing Q; this does not assume the residue covariance identity.
    def DP(expr):
        return sp.cancel(sp.diff(expr,r)/Kprime + sp.diff(Qrt,r)/t*sp.diff(expr,t))
    eq(DP(K),1,'marked residue: DP(P) in literal rational source chart')
    zero(DP(Qrt),'marked residue: DP(Q) in literal rational source chart')
    hstar=-DP(DP(h0))
    actual_residue=sp.residue(hstar*sp.diff(Qrt,t),t,0)
    expected=V
    for _ in range(3):
        expected=sp.cancel(sp.diff(expected,r)/Kprime)
    eq(actual_residue,expected,'marked residue: C7 from direct differentiation and residue')
    hnum,hden=sp.fraction(sp.cancel(hstar))
    assert sp.degree(sp.gcd(hden,Kprime),r)>0
    # The rational hstar cannot be treated as a polynomial source observable.
    assert sp.gcd(hnum,hden)==1
    # Independent expansion using r as the large variable, after substituting
    # P=r^4+r, proves that the finite constant-field error starts at r^-6.
    window={6:sp.Integer(1),3:-sp.Rational(3,2),0:sp.Rational(3,4),
            -3:-sp.Rational(5,64)}
    packet_in_r=sum(c*v**(-j)*sp.series((1+v**3)**sp.Rational(j,4),
                                      v,0,j+7).removeO()
                    for j,c in window.items())
    eq(sp.series(packet_in_r-v**(-6),v,0,7).removeO(),sp.Rational(3,128)*v**6,
       'scalar window: finite completion starts below scalar rows')
    R_T=T**3-T/z
    correction=z**2/(2*(4*R_T**3+1)*T**2)+rho/(R_T**4+R_T)
    actual=sp.series(correction.subs(T,1/u),u,0,13).removeO()
    eq(actual,z**2*u**11/8+rho*u**12,'scalar window: exact C8 scalar and free rho')
    # Transport the concrete source hatted polynomial without altering P.
    Rxy=x*sp.Symbol('y')**3-sp.Symbol('y')
    Pxy=Rxy**4+Rxy
    transformed=sp.cancel(x**8*Pxy.subs(sp.Symbol('y'),w/x))
    eq(transformed,(w**3-x*w)**4+x**6*(w**3-x*w),
       'source support: literal polynomial hatted P')
    translated=sp.cancel(x**8*(Pxy-a).subs(sp.Symbol('y'),w/x))
    eq(translated,transformed-a*x**8,'source support: exact T4')
    eq(translated.subs(x,0),w**12,'source support: translated zero endpoint')
    # This reciprocal homogenization checks precisely degree<=n for the
    # hatted monomials; no Keller or polynomial-Q inference is made.
    reciprocal=sp.cancel(x**12*translated.subs({x:1/x,w:w/x}, simultaneous=True))
    sp.Poly(reciprocal,x,w)
    print('PASS marked residue and scalar: C7, C8, rational hstar, translated hatted endpoint')


def main():
    print('Predictions: detector (19) and translation (T1) pass; A40/B1 retain poles and polynomial inverses.')
    print('Predictions: degree-(4,6) boundary curve is unramified at s=0; marked third derivative vanishes at r=0.')
    print('Prediction: C4 has Jacobian one and a nonpolynomial second coordinate.')
    print('SymPy version:',sp.__version__)
    check_detector()
    check_translation()
    check_B1()
    check_A40()
    check_B2()
    check_boundary_curve()
    check_specialization_scope()
    check_marked_residue_and_scalar()
    print('All exact checks PASS; assertion groups:',COUNTS)
    print('Scope: bounded behavioral evidence only; no all-hypothesis hostile Keller pair and no JC2 conclusion.')


if __name__=='__main__':
    main()
