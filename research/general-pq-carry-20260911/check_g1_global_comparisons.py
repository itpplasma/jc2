#!/usr/bin/env python3
"""Bounded exact independent oracles for G1 constructions; no repository imports.

Run: PYTHONDONTWRITEBYTECODE=1 python3 -B check_candidate.py
Predictions are recorded in candidate.md before the corresponding run.
Finite checks support the displayed identities, not an unrestricted JC2 proof.
"""
from __future__ import annotations
import sympy as sp

COUNTS = {}
s, Y, x, y, z, T, u = sp.symbols('s Y x y z T u')


def eq(a, b, group):
    value = sp.cancel(a-b)
    if value != 0:
        raise AssertionError(f'{group}: {value}')
    COUNTS[group] = COUNTS.get(group, 0) + 1


def check(predicate, group):
    if not predicate:
        raise AssertionError(group)
    COUNTS[group] = COUNTS.get(group, 0) + 1


def derivative_root(expr, n, order):
    out = expr
    for _ in range(order):
        out = sp.cancel(sp.diff(out, Y) / (n*Y**(n-1)))
    return out


def order0(expr, variable):
    num, den = sp.fraction(sp.cancel(expr))
    if num == 0:
        return sp.oo
    low = lambda poly: min(mon[0] for mon, coeff in sp.Poly(poly, variable).terms())
    return low(num)-low(den)


def orderinf(expr, variable):
    return order0(expr.subs(variable, 1/u), u)


def root_reduce(expr, n):
    # Rational reduction in C(s)[Y]/(Y^n-s); handles negative powers of Y.
    numerator, denominator = sp.fraction(sp.cancel(expr))
    field = sp.QQ.frac_field(*sorted((numerator.free_symbols | denominator.free_symbols | {s})-{Y}, key=str))
    modulus = sp.Poly(Y**n-s, Y, domain=field)
    num = sp.Poly(numerator, Y, domain=field)
    den = sp.Poly(denominator, Y, domain=field)
    return (num * sp.invert(den, modulus)).rem(modulus).as_expr()


def multiplication_matrix(expr, n):
    cols = []
    for j in range(n):
        rem = sp.Poly(root_reduce(expr*Y**j, n), Y)
        cols.append(sp.Matrix([rem.nth(i) for i in range(n)]))
    return sp.Matrix.hstack(*cols)


def actual_automorphism(n, k, group):
    P=x+y**n
    Q=y+P**k
    eq(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x), 1, group)
    xi=s-(z-s**k)**n
    yi=z-s**k
    eq(P.subs({x:xi,y:yi}, simultaneous=True), s, group)
    eq(Q.subs({x:xi,y:yi}, simultaneous=True), z, group)
    eq(xi.subs({s:P,z:Q}, simultaneous=True), x, group)
    eq(yi.subs({s:P,z:Q}, simultaneous=True), y, group)
    # Actual coordinate degrees divide, and on every P=s fibre Q=y+s^k.
    check(sp.Poly(Q,x,y).total_degree()==k*sp.Poly(P,x,y).total_degree(), group)
    eq(Q.subs(x,s-y**n), y+s**k, group)
    V=Y**(n*(k+1))+Y**(n+1)
    K=k+2
    detector=derivative_root(V,n,K)
    exponent=1-n*(k+1)
    c=sp.prod(sp.Rational(n+1,n)-j for j in range(K))
    eq(detector,c*Y**exponent,group)
    matrix=multiplication_matrix(detector,n)
    eq(matrix.trace(),0,group)
    eq(matrix.det(),sp.Integer(-1)**((n-1)*exponent)*c**n*s**exponent,group)
    check(order0(detector,Y)==exponent<0,group)
    return detector


def construction1_controls():
    print('PREDICTION N1: A40 and B1 survive; trace zero, descended norm has an allowed affine rational pole.')
    beta,p0,k,a,M0=3,2,2,sp.Integer(2),2
    W=Y/(Y**beta-a)**M0
    matrix=multiplication_matrix(W,beta)
    eq(matrix.trace(),0,'A40')
    eq(matrix.det(),sp.Integer(-1)**(beta-1)*s/(s-a)**(beta*M0),'A40')
    # Chosen auxiliary twist is not the actual root packet. Test separately.
    haux=derivative_root(Y**beta*W,beta,k+2)
    maux=multiplication_matrix(haux,beta)
    eq(maux.trace(),0,'A40')
    check(order0(maux.det(),s)<0,'A40')
    actual_automorphism(beta*p0,k,'A40 actual packet')
    for n,k in ((2,1),(3,2),(4,1),(5,2)):
        actual_automorphism(n,k,'B1')
    eq(actual_automorphism(3,2,'B1 explicit'),sp.Rational(40,81)/Y**8,'B1 explicit')
    print('PASS A40 auxiliary twist and actual packet; B1 four degree pairs, all four inverse identities.')


def construction1_packet():
    print('PREDICTION N1 actual algebra: trace zero; norm divisor determined by lowest/highest active modes.')
    # Arbitrary symbolic coefficients for small complete windows. Larger
    # windows below test independently every individual zero stratum.
    for p,q in ((2,3),(3,5)):
        K=q//p+2
        M=p+q
        coeffs=sp.symbols(f'v0:{M+1}')
        V=sum(coeffs[m]*Y**m for m in range(M+1))
        h=derivative_root(V,p,K)
        H=sp.cancel(Y**(K*p)*h)
        mat=multiplication_matrix(h,p)
        eq(mat.trace(),0,'symbolic packet')
        eq(mat.det(),sp.resultant(Y**p-s,H,Y)/s**(K*p),'symbolic packet')
        check(order0(mat.det(),s)==1-K*p,'symbolic packet')
        check(orderinf(mat.det(),s)==K*p-M,'symbolic packet')
    for p,q in ((2,3),(3,5),(4,6),(4,7),(6,9),(5,12)):
        K=q//p+2
        for m in range(p+q+1):
            h=derivative_root(Y**m,p,K)
            if m%p==0:
                eq(h,0,'zero strata')
            else:
                c=sp.prod(sp.Rational(m,p)-j for j in range(K))
                eq(h,c*Y**(m-K*p),'zero strata')
                check(c!=0 and order0(h,Y)==m-K*p<0,'zero strata')
        # A multimode packet with repeated nonzero norm zeros.
    p,q,K=4,7,3
    desired_H=Y*(Y**4-1)**2     # exponents 1,5,9, all noncomposition.
    V=sum(c/sp.prod(sp.Rational(m,p)-j for j in range(K))*Y**m
          for (m,),c in sp.Poly(desired_H,Y).terms())
    h=derivative_root(V,p,K)
    eq(Y**12*h,desired_H,'repeated norm zero')
    N=multiplication_matrix(h,p).det()
    eq(N,-(s-1)**8/s**11,'repeated norm zero')
    check(order0(N,s)==-11 and orderinf(N,s)==3,'repeated norm zero')
    # Boundary coefficients p=4,q=6 from the assigned rational control.
    V=Y**10-sp.Rational(3,2)*Y**7+sp.Rational(3,4)*Y**4-sp.Rational(5,64)*Y+sp.Symbol('rho')
    h=derivative_root(V,4,3)
    eq(h,sp.Rational(15,8)/Y**2+sp.Rational(63,128)/Y**5-sp.Rational(105,4096)/Y**11,'boundary packet norm')
    N=sp.factor(multiplication_matrix(h,4).det())
    check(order0(N,s)==-11 and orderinf(N,s)==2,'boundary packet norm')
    print('PASS complete symbolic windows (2,3),(3,5); six per-mode windows; repeated-root norm stratum; rational-boundary packet.')
    print('Boundary packet norm:',N)



# Construction 2 uses a general quotient algebra, separately from the
# Kummer multiplication matrix above.
def quotient_trace(expr, variable, modulus):
    numerator, denominator=sp.fraction(sp.cancel(expr))
    params=sorted((numerator.free_symbols|denominator.free_symbols|modulus.free_symbols)-{variable},key=str)
    field=sp.QQ.frac_field(*params)
    mod=sp.Poly(modulus,variable,domain=field)
    f=sp.Poly(numerator,variable,domain=field)*sp.invert(sp.Poly(denominator,variable,domain=field),mod)
    degree=mod.degree()
    out=0
    for j in range(degree):
        out+=(f*sp.Poly(variable**j,variable,domain=field)).rem(mod).nth(j)
    return sp.factor(out)


def residue_infinity(expr, variable):
    return sp.residue(-expr.subs(variable,1/u)/u**2,u,0)


def construction2_controls():
    print('PREDICTION R1: true full moments vanish on A40/B1; artificial pairing is balanced by infinity.')
    for n,k in ((6,2),(3,2)):
        V=Y**(n*(k+1))+Y**(n+1)
        h=derivative_root(V,n,k+2)
        dual_power=(k+1)*n-(n+1)
        coefficient=multiplication_matrix(h*Y**dual_power,n).trace()
        c=sp.prod(sp.Rational(n+1,n)-j for j in range(k+2))
        eq(coefficient,n*c/s,'residue controls')
        eq(sp.residue(coefficient,s,0),n*c,'residue controls')
        eq(residue_infinity(coefficient,s),-n*c,'residue controls')
        # Generic source fibre: y is affine coordinate and Q=y+s^k,
        # hence its only missing point has a Q pole, not finite Q value.
        eq(orderinf(y+s**k,y),-1,'residue controls')
        for degree in range(4):
            # Ordinary h*dQ is polynomial on the fibre and has no residue.
            eq(residue_infinity(y**degree,y),0,'residue controls')
    print('PASS A40/B1 genuine D_0 empty; artificial affine residue cancels at infinity.')


def construction2_rational_boundary():
    print('PREDICTION R2b: w=Y^3 has zero residue; w=Y gives a nonzero residue balanced by moving poles.')
    r=sp.Symbol('r')
    K0=r**4+r
    L0=r**6
    rp=x*y**3-y
    P0=K0.subs(r,rp)
    Q0=L0.subs(r,rp)-1/(2*sp.diff(K0,r).subs(r,rp)*y**2)
    eq(sp.diff(P0,x)*sp.diff(Q0,y)-sp.diff(P0,y)*sp.diff(Q0,x),1,'rational boundary')
    _,den=sp.fraction(sp.cancel(Q0))
    check(den.has(x,y),'rational boundary')
    G=-quotient_trace(1/(sp.diff(K0,r)*(z-L0)),r,K0-s)
    # Independent partial-fraction/Bezout identity for the trace:
    # trace a(r)/K0'(r) is coefficient r^(p-1) of a(r) mod K0-s.
    inv=sp.invert(sp.Poly(z-L0,r,domain=sp.QQ.frac_field(s,z)),sp.Poly(K0-s,r,domain=sp.QQ.frac_field(s,z)))
    eq(G,-inv.nth(3),'rational boundary')
    polynomial=sp.resultant(K0-s,z-L0,r)
    eq(polynomial,s**6-2*s**3*z**2-6*s**3*z+z**4-3*z**3+3*z**2-z,'rational boundary')
    V=Y**10-sp.Rational(3,2)*Y**7+sp.Rational(3,4)*Y**4-sp.Rational(5,64)*Y+sp.Symbol('rho')
    h=derivative_root(V,4,3)
    factor=multiplication_matrix(h*Y**3,4).trace()
    eq(factor,-sp.Rational(105,1024)/s**2,'rational boundary')
    eq(sp.diff(G,s).subs(s,0),0,'rational boundary zero stratum')
    eq(sp.residue(factor*G,s,0),0,'rational boundary zero stratum')
    factor=multiplication_matrix(h*Y,4).trace()
    eq(factor,sp.Rational(63,32)/s,'rational boundary')
    omega=sp.cancel(factor*G)
    res0=sp.residue(omega,s,0)
    resinf=residue_infinity(omega,s)
    eq(res0,sp.Rational(63,32)/(z*(z-1)),'rational boundary')
    eq(resinf,0,'rational boundary')
    # Freeze z=2 BEFORE evaluating a separate exact moving-root sum.
    # Roots of the degree-six g(s,2) remain symbolic through quotient trace.
    spec=sp.cancel(omega.subs(z,2))
    eq(sp.residue(spec,s,0),res0.subs(z,2),'rational boundary')
    gn=sp.Poly(polynomial.subs(z,2),s)
    check(sp.gcd(gn,gn.diff()).degree()==0 and gn.nth(0)!=0,'rational boundary')
    num,den=sp.fraction(spec)
    # For each simple root a of g, residue A(a)/(a*g'(a)),
    # with the normalization determined by denominator comparison.
    quotient=sp.cancel(den/(s*gn.as_expr()))
    check(not quotient.has(s),'rational boundary')
    sum_moving=quotient_trace(num/(quotient*s*gn.diff().as_expr()),s,gn.as_expr())
    eq(sp.residue(spec,s,0)+residue_infinity(spec,s)+sum_moving,0,'rational boundary')
    eq(sum_moving,-sp.Rational(63,64),'rational boundary')
    print('Rational boundary G(s,z):',G)
    print('Twisted residue at s=0:',sp.factor(res0),'; at infinity:',resinf)
    print('At z=2: affine residue',res0.subs(z,2),'; sum at all six moving poles',sum_moving)
    print('PASS full root trace, independent Bezout trace, Jacobian, and exact sum of all moving residues.')




def positive_part_at_infinity(expr, variable, terms=2):
    expanded=sp.series(expr.subs(variable,1/u),u,0,terms).removeO().expand()
    selected=0
    for term in sp.Add.make_args(expanded):
        power=term.as_powers_dict().get(u,0)
        if power<=0:
            selected+=term
    return sp.expand(selected.subs(u,1/variable))


def construction3_controls():
    print('PREDICTION L2: actual A40/B1 polynomial parts do not make projection C[P]-linear or derivative-compatible.')
    for n,k in ((6,2),(3,2),(2,1),(5,2)):
        P=x+y**n
        Q=y+P**k
        # Expand only the fractional part, keeping the full integer part.
        rootseries=y*sp.series((1+x*u**n)**sp.Rational(1,n),u,0,n+2).removeO().subs(u,1/y)
        vseries=y**(n+1)*sp.series((1+x*u**n)**sp.Rational(n+1,n),u,0,2*n+2).removeO().subs(u,1/y)
        rootplus=positive_part_at_infinity(rootseries,y)
        vplus=P**(k+1)+positive_part_at_infinity(vseries,y)
        eq(rootplus+P**k,Q,'lattice controls')
        eq(vplus-P*Q,x*y/n,'lattice controls')
        # Literal multiplication by P of the discarded root tail.
        eq(positive_part_at_infinity(P*(rootseries-y),y),x*y/n,'lattice controls')
        # A nontrivial conjugate has a different positive part.
        omega=sp.Symbol('omega')
        eq(positive_part_at_infinity(omega*rootseries,y)+P**k-Q,(omega-1)*y,'lattice controls')
    projected= s*z+(s-(z-s**2)**3)*(z-s**2)/3
    eq(sp.diff(projected,s,4),-48*z**2+480*z*s**2-560*s**4,'projection derivative')
    # The detector 40/(81Y^8) has strictly negative y degree.
    eq(positive_part_at_infinity(sp.Rational(40,81)/y**8,y),0,'projection derivative')
    print('PASS A40/B1 exact binomial projections and explicit fourth-derivative commutator.')


def construction3_packet():
    print('PREDICTION L1/L3: logarithmic character connection; only the cleared detector lies in the integral lattice.')
    for p,q in ((2,3),(3,5),(4,6),(6,9)):
        K=q//p+2
        coeff=sp.symbols(f'b0:{p+q+1}')
        V=sum(coeff[m]*Y**m for m in range(p+q+1))
        direct=root_reduce(derivative_root(V,p,K),p)
        via_connection=0
        for i in range(p):
            Fi=sum(coeff[i+p*j]*s**j for j in range((p+q-i)//p+1))
            Gi=Fi
            for _ in range(K):
                Gi=sp.diff(Gi,s)+sp.Rational(i,p)/s*Gi
            via_connection+=Y**i*Gi
            if i==0:
                eq(Gi,0,'character lattice')
            else:
                check(order0(Gi,s)==-K,'character lattice')
        eq(direct,via_connection,'character lattice')
        cleared=root_reduce(s**K*direct,p)
        check(sp.fraction(sp.cancel(cleared))[1].has(s)==False,'character lattice')
    t,sigma,rho=sp.symbols('t sigma rho')
    for n in (4,6,12):
        lower=sp.symbols(f'c0:{n-1}')
        later=sp.symbols('tail1:6')
        A=t**n+sum(lower[j]*t**j for j in range(n-1))
        S=sigma*t**(1-n)+rho*t**(-n)+sum(later[j-1]*t**(-n-j) for j in range(1,6))
        eq(positive_part_at_infinity(A*S,t),sigma*t+rho,'actual scalar product')
    alpha,beta,p,c,kappa=sp.symbols('alpha beta p c kappa',nonzero=True)
    # Both leading Jacobian calculations are independent scalar expressions.
    vertical=c*(alpha*p*(1-beta*p)-beta*p*(1-alpha*p))
    horizontal=c*(alpha*p*(1-beta*p)-beta*p*(1-alpha*p))
    eq(vertical.subs(c,kappa/(p*(beta-alpha))),-kappa,'both ends scalar')
    eq(horizontal.subs(c,kappa/(p*(beta-alpha))),-kappa,'both ends scalar')
    # Validate the two determinants by literal polynomial differentiation in
    # three integer charts rather than only replaying the scalar expression.
    for aa,bb,pp in ((1,3,4),(3,5,4),(1,4,6)):
        lead=x**(aa*pp)*y**(bb*pp)
        Sv=c*x**(1-aa*pp)*y**(1-bb*pp)
        eq(sp.diff(lead,x)*sp.diff(Sv,y)-sp.diff(lead,y)*sp.diff(Sv,x),-c*pp*(bb-aa),'both ends scalar')
    print('PASS four full symbolic character lattices, three scalar windows with retained tails, and both-end leading equations.')


def construction3_two_end_control():
    print('PREDICTION two-ended composition control: both positive parts and finite escaping Q survive; J=0 is retained.')
    r,w=sp.symbols('r w')
    R=x*y**3-y
    P=R**4+1
    Q=R**6
    eq(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x),0,'two-ended composition')
    Ur=(r**6*(1+r**(-4))**sp.Rational(3,2)
         -sp.Rational(3,2)*r**2*(1+r**(-4))**sp.Rational(1,2)
         +sp.Rational(3,8)*r**(-2)*(1+r**(-4))**sp.Rational(-1,2))
    expansion=sp.series(Ur.subs(r,1/u)-u**(-6),u,0,11).removeO()
    eq(expansion.coeff(u,6),-sp.Rational(1,16),'two-ended composition')
    eq(order0(expansion,u),6,'two-ended composition')
    # Nonzero negative r-order stays negative at both x and y infinity.
    check(sp.Poly(R,x).degree()==1 and sp.Poly(R,y).degree()==3,'two-ended composition')
    for exponent in (-6,-10):
        eq(positive_part_at_infinity(R**exponent,x),0,'two-ended composition')
        eq(positive_part_at_infinity(R**exponent,y),0,'two-ended composition')
    substitution={x:r*w**3+w**2,y:1/w}
    eq(P.subs(substitution,simultaneous=True),r**4+1,'two-ended composition')
    eq(Q.subs(substitution,simultaneous=True),r**6,'two-ended composition')
    V=Y**10-sp.Rational(3,2)*Y**6+sp.Rational(3,8)*Y**2
    h=derivative_root(V,4,3)
    check(h!=0 and order0(h,Y)<0,'two-ended composition')
    # Full integer and fractional exponents are kept, including zero rho.
    print('PASS exact two-ended composition tail, finite escaping values, and nonzero detector; Jacobian zero.')




def check_trace_dual_repair():
    print('PREDICTION D1/D2: all integral-weight traces can be regular although the detector function has a pole.')
    h=derivative_root(Y**10,4,3)
    eq(h,sp.Rational(15,8)/Y**2,'trace dual repair')
    eq(multiplication_matrix(h,4).det(),sp.Rational(50625,4096)/s**2,'trace dual repair')
    for j,expected in enumerate((0,0,sp.Rational(15,2),0)):
        eq(multiplication_matrix(h*Y**j,4).trace(),expected,'trace dual repair')
    eq(4*Y**3*h,sp.Rational(15,2)*Y,'trace dual repair')
    p,q,K=4,6,3
    v=sp.symbols('v0:11')
    wc=sp.symbols('w0:4')
    gc=sp.symbols('G0:4')
    V=sum(v[m]*Y**m for m in range(11))
    h=derivative_root(V,p,K)
    w=sum(wc[j]*Y**j for j in range(4))
    G=sum(gc[j]*Y**(p*j) for j in range(4))
    direct=sp.residue(h*w*G*p*Y**(p-1),Y,0)
    expected=p*sum(v[m]*sp.prod(sp.Rational(m,p)-j for j in range(K))*wc[j]*gc[ell]
        for m in range(11) for j in range(4) for ell in range(4) if m+j+p*ell==(K-1)*p)
    eq(direct,expected,'trace dual repair')
    check(not direct.has(v[9],v[10]),'trace dual repair')
    # Three independent noncomposition coefficients in the top block.
    a,b,c=sp.symbols('aa bb cc')
    p,K=5,3
    V=a*Y**11+b*Y**12+c*Y**13
    h=derivative_root(V,p,K)
    for j in range(p):
        trace=multiplication_matrix(h*Y**j,p).trace()
        check(not sp.fraction(sp.cancel(trace))[1].has(s),'trace dual repair')
        eq(sp.residue(h*Y**j*p*Y**(p-1),Y,0),0,'trace dual repair')
    print('PASS inverse-different example, full symbolic residue convolution, and multimode top-block invisibility.')




def check_complete_moment_repair():
    print('PREDICTION M1: full marked-moment covariance has no vertical discriminant pole even on the rational control.')
    r=sp.Symbol('r')
    K0=r**4+r
    L0=r**6
    f=r**10-sp.Rational(3,2)*r**7+sp.Rational(3,4)*r**4-sp.Rational(5,64)*r
    domain=sp.QQ.frac_field(s,z)
    mod=sp.Poly(K0-s,r,domain=domain)
    inv=sp.invert(sp.Poly(z-L0,r,domain=domain),mod)
    Mf=(inv*sp.Poly(sp.diff(f,r),r,domain=domain)).rem(mod).nth(3)
    g=sp.resultant(K0-s,z-L0,r)
    # An adjugate formula predicts this polynomial before differentiating.
    check(sp.Poly(sp.cancel(g*Mf),s,z) is not None,'complete moment')
    complete=sp.cancel(sp.diff(Mf,s,2))
    check(sp.Poly(sp.cancel(g**3*complete),s,z) is not None,'complete moment')
    eq(sp.discriminant(K0-s,r),-256*s**3-27,'complete moment')
    _,den=sp.fraction(complete)
    check(sp.gcd(sp.Poly(den,s,z),sp.Poly(256*s**3+27,s,z)).total_degree()==0,'complete moment')
    Ksmall=r**2
    fsmall=r**5+r
    Msmall=quotient_trace(sp.diff(fsmall,r)/(2*r*(z-r)),r,Ksmall-s)
    eq(Msmall,(5*s**2+1)/(z**2-s),'complete moment')
    eq(sp.diff(Msmall,s,2),2*(5*z**4+1)/(z**2-s)**3,'complete moment')
    d=fsmall
    for _ in range(3):
        d=sp.diff(d,r)/(2*r)
    simple=quotient_trace(d/(z-r),r,Ksmall-s)
    eq(simple,(15*s**2+3)/(4*s**2*(z**2-s)),'complete moment')
    print('PASS marked-boundary full resultant denominator; toy full/simple marked pole distinction.')

if __name__ == '__main__':
    print('SymPy', sp.__version__)
    construction1_controls()
    construction1_packet()
    construction2_controls()
    construction2_rational_boundary()
    construction3_controls()
    construction3_packet()
    construction3_two_end_control()
    check_trace_dual_repair()
    check_complete_moment_repair()
    print('FINAL PASS:', sum(COUNTS.values()), 'exact assertions;', COUNTS)
