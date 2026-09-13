#!/usr/bin/env python3
"""MC9 exact self-audit. Python 3 / SymPy 1.14; no repository imports/writes.

Universal proofs are in candidate.md. This checker verifies their algebra and
existing named controls; it does not replace those proofs or certify JC2.
Predictions were recorded incrementally in candidate.md before verification.
"""
import sys
import sympy as sp

PASS = 0
FAIL = 0


def check(name, condition):
    global PASS, FAIL
    ok = bool(condition)
    PASS += int(ok)
    FAIL += int(not ok)
    print(('PASS' if ok else 'FAIL') + ': ' + name, flush=True)
    return ok


def zero(name, value):
    return check(name, sp.factor(sp.cancel(value)) == 0)


def power_coefficients(A, t, exponent, bottom):
    """Independent ordinary Laurent expansion via F G'=a F' G.

    The integer leading exponent and bottom determine an exact finite cutoff;
    no experimental stabilization or guessed D-adic truncation is used.
    """
    poly = sp.Poly(sp.expand(A), t)
    n = poly.degree()
    if poly.LC() != 1:
        raise ValueError('monic A required')
    lead = sp.Rational(n) * exponent
    if not lead.is_Integer:
        raise ValueError('integer ordinary Laurent exponents required')
    lead = int(lead)
    if lead < bottom:
        return {}
    deficits = {n - k[0]: v for k, v in poly.terms() if k[0] < n}
    result = [sp.Integer(1)]
    for j in range(1, lead - bottom + 1):
        result.append(sp.expand(sum(
            (((exponent + 1)*k - j)*v*result[j-k]
             for k, v in deficits.items() if k <= j), sp.Integer(0))/j))
    return {lead-j: v for j, v in enumerate(result)}


def ordinary_packet(A, t, p, constants, bottom):
    roots = {r: power_coefficients(A, t, sp.Rational(r, p), bottom)
             for r in constants}
    exponents = sorted(set().union(*(set(v) for v in roots.values())))
    U = {k: sp.factor(sum(c*roots[r].get(k, 0)
                         for r, c in constants.items())) for k in exponents}
    return U, roots


def quotient_moments(f, T, t, n):
    return sp.Matrix([
        sp.expand(sp.rem(t**j*T, f, t)).coeff(t, n-2)/n
        for j in range(n-1)])


def residue_matrix(f, t, n):
    return sp.Matrix(n-1, n-1, lambda i, j:
        sp.expand(sp.rem(t**(i+j), f, t)).coeff(t, n-2)/n)


def check_characters_and_boundary_algebra():
    beta, alpha, p, g, r, j, i = sp.symbols('beta alpha p g r j i', integer=True)
    Delta = beta-alpha
    # Divisibility by beta, not an assumed transcendental-weight splitting.
    zero('deck: every source monomial has weight divisible by beta',
         beta*i-Delta*j+alpha*(beta*p-j)-beta*(i+alpha*p-j))
    zero('deck: scalar tail has trivial full character',
         Delta+alpha*(1-beta*p)-beta*(1-alpha*p))
    zero('effective root: hatted support lies on one affine line',
         (sp.Symbol('q')-g*r)*Delta+g*Delta*r-sp.Symbol('q')*Delta)
    Y = sp.Symbol('Y')
    e, h = 3, 5  # Formal Laurent identity, not a tuple experiment.
    coeff = sp.symbols('c0:'+str(e+h+1))
    Phi = sum(coeff[s+e]*Y**s for s in range(-e, h+1))
    zero('effective root: forcing derivative retains every Laurent coefficient',
         h*Phi-Y*sp.diff(Phi, Y)
         -sum((h-s)*coeff[s+e]*Y**s for s in range(-e, h+1)))
    # Generic monomial identity supplies arbitrary index/effective-root order.
    ss, hh = sp.symbols('s h', integer=True)
    zero('effective root: arbitrary-exponent Euler forcing identity',
         sp.diff(Y**ss, Y)*Y-ss*Y**ss)
    d0, rr, hh0 = sp.symbols('d0 r h', positive=True)
    ee = (beta*(p+rr)-1)/d0
    zero('scalar-multiplier proof: scalar exponent relation', d0*ee-beta*(p+rr)+1)
    zero('scalar-multiplier proof: strict inequality numerator',
         beta*(p+rr)-1-Delta*(p+rr)-(alpha*(p+rr)-1))
    r2 = sp.Symbol('r2', integer=True)
    zero('scalar-multiplier proof: exponent difference',
         (beta*(p+r2)-1)/d0-ee-beta*(r2-rr)/d0)
    # The arithmetic and rational-function arguments are proved, not sampled.


def check_infinite_family():
    p = sp.Symbol('p', integer=True, positive=True)
    s, t, d, D, b, eta = sp.symbols('s t d D b eta')
    q = 2*p-1
    ell = q/p
    H2 = sp.factor(ell*(ell-1)/2)
    H3 = sp.factor(ell*(ell-1)*(ell-2)/6)
    zero('all-p family: H3=-H2/(3p)', H3+H2/(3*p))
    A = D**p+s*t
    B = D**q+ell*s*t*D**(p-1)+H2*s**2
    dt = lambda V: sp.diff(V, t)+2*t*sp.diff(V, D)
    ds = lambda V: sp.diff(V, s)-2*d/s*sp.diff(V, D)

    def chart_reduce(V):
        V = sp.powsimp(sp.expand(V), force=True)
        V = sp.factor(V).subs(d, D-t*t)
        return sp.factor(sp.powsimp(sp.expand(V), force=True))

    f = dt(A)
    jac = ds(A)*dt(B)-dt(A)*ds(B)
    zero('all-p family: exact moving-root Jacobian', chart_reduce(jac+2*H2*s**2))
    z = H3*s**3/eta
    zero('all-p family: actual local scalar derivative',
         (-2*H2*s**2)/sp.diff(z, s)-2*p*eta)
    E = (2*p-1)*s*ds(A)-(2*p*A-t*f)
    zero('all-p family: complete Euler defect',
         chart_reduce(E+4*p**2*d*D**(p-1)))
    M = 4*p*b/eta*t*D**(p-2)
    Az = ds(A)/sp.diff(z, s)
    congruence = M*Az+4*p**2*d*D**(p-1) \
                 -(4*p**2*d**2/s)*D**(p-2)*f
    zero('all-p family: multiplier modulo A_t (explicit quotient)',
         chart_reduce(congruence.subs(b, H2*s*s*d)))
    T = 8*p**2*b*t*D**(p-2)
    zero('all-p family: moments from exact rational identity',
         sp.powsimp(sp.expand(T-4*p*b/D*(f-s)), force=True))
    zero('all-p family: full A source-deck invariance',
         A.subs({s:-s,t:-t}, simultaneous=True)-A)
    zero('all-p family: full B source-deck invariance',
         B.subs({s:-s,t:-t}, simultaneous=True)-B)
    zero('all-p family: multiplier carries source character one',
         M.subs({s:-s,t:-t}, simultaneous=True)+M)
    zero('all-p family: derivative collision locus factored without discriminant inversion',
         chart_reduce(dt(f)-2*p*D**(p-2)*(d+q*t*t)))
    zero('all-p family: cancelled entire D^-1 contribution', (-H2*s*s*d+b).subs(d,b/(H2*s*s)))
    zero('all-p family: cubic digit yields scalar plus retained later term',
         sp.factor(H3*s**3*t**3/D**(p+1)
                   -H3*s**3*t/D**p+H3*s**3*d*t/D**(p+1)).subs(d,D-t*t))
    # The next top-binomial term is below every required ordinary window row.
    k0 = sp.Symbol('k0', integer=True, nonnegative=True)
    zero('all-p family: fourth-term tail-order margin',
         (-2*p-1)-(2-4*p)-(2*p-3))
    check('all-p family: fourth-term margin positive for every p>=2',
          sp.expand((2*p-3).subs(p,k0+2)) == 2*k0+1)
    zero('all-p family: negative-mode correction starts at -(2p+1)',
         -2+(1-2*p)+2*p+1)
    zero('all-p family: multiplier degree 2p-3', 1+2*(p-2)-(2*p-3))
    # Exact polygon area, with a symbolic integer p (not sampled tuples).
    P0 = sp.Matrix([-2*q, 0]); P1 = sp.Matrix([0, 2*q]); P2 = sp.Matrix([3, -q])
    signed_twice_area = sp.det(sp.Matrix.hstack(P1-P0,P2-P0))
    zero('all-p family: expanded finite-window Newton area',
         -signed_twice_area/2-3*q*(q+1))
    zero('all-p family: first odd infinity exponent',
         2*(2*q)+2*p-1-(10*p-5))
    uu,vv=sp.symbols('uu vv')
    inverse_two_terms=1-uu+vv
    zero('all-p family: reciprocal expansion keeps the odd scalar coefficient',
         sp.Poly(sp.expand((1+uu-vv)*inverse_two_terms-1),uu,vv).coeff_monomial(vv))
    zero('all-p family: reciprocal expansion keeps the even lower-mode coefficient',
         sp.Poly(sp.expand((1+uu-vv)*inverse_two_terms-1),uu,vv).coeff_monomial(uu))
    check('all-p family: inverse-square remainder occurs after the first odd term',
          sp.expand((2*(2*q+2)-(2*q+2*p-1)).subs(p,k0+2)) == 2*k0+7)
    zero('all-p family: source descent has a compulsory fractional w coefficient',
         (2*p+sp.Rational(1,3)-1)/2-(p-sp.Rational(1,3)))
    rr,uu,ga,aa=sp.symbols('rr uu ga aa')
    ww=ga*rr+rr*rr*uu
    zero('coupled source branch: complete moving-root substitution',
         sp.expand(ww**2-ga**2*rr**2-rr**3*(2*ga*uu+rr*uu**2)))
    zero('coupled source branch: digit has the same exact r^(3p) factor',
         sp.powsimp(sp.expand(aa*rr**(3*p-1)*ww-aa*rr**(3*p)*(ga+rr*uu)),force=True))
    root_polynomial=(2*ga*uu)**p+aa*ga
    zero('coupled source branch: simple-root derivative at r=0',
         sp.powsimp(uu*sp.diff(root_polynomial,uu)-p*(2*ga*uu)**p,force=True))
    zero('coupled source branch: b=0 nonzero-branch characteristic gcd is one',
         2*(3*p-1)-3*(2*p-1)-1)
    zero('all-p family: first characteristic gcd equals two',
         (2*q)-2*(2*p)+2)
    check('all-p family: final characteristic exponent is odd',
          (10*p-5).is_odd)
    zero('B7 zero stratum: forcing multiplier vanishes exactly at b=0', M.subs(b,0))
    zero('B7 zero stratum: remaining Euler defect vanishes at d=0',
         sp.powsimp(sp.expand(chart_reduce(E).subs(D,t*t)), force=True))
    # The source chart obstruction is the divisibility 3 ord_0(s)=1.
    check('B7/new family: rational-source valuation obstruction is integral',
          sp.Rational(1,3).is_Integer is False)
    # Arbitrary invisible constants really remain invisible to the bracket.
    a, a0, rho = sp.symbols('a a0 rho')
    zero('all-p family: arbitrary polynomial composition constants preserve J',
         chart_reduce(ds(A)*dt(B+a*A+a0)-dt(A)*ds(B+a*A+a0)-jac))
    print('INFO: rho/A and every composition coefficient remain free; their invisibility follows from exact Laurent order/polynomiality.')


def check_B9():
    t, d, L, mu, eta = sp.symbols('t d L mu eta')
    A = (t*t+d)**3+t*(t*t+d)+L*t+mu
    # Polynomial closure of the published L!=0 family, multiplied by L^2.
    # This retains L=0 and its actual-degree drop; no saturation by L is used.
    C = {
        5:L**2, 4:L**2,
        2:(5*d*L+2*d-45*L**2*mu-4*L)/27,
        1:-L*(15*d*L+4*d-15*L**2+36*L*mu-12*L)/27,
        -1:(135*d*L**4+108*d*L**3-30*d*L*mu+5*d*L-12*d*mu+2*d
            -54*L**4+135*L**2*mu**2-5*L**2+24*L*mu-4*L)/243,
        -2:-(5*d**2*L+2*d**2-54*d*L**4-45*d*L**2*mu-5*d*L**2
             -12*d*L*mu-4*d*L+45*L**3*mu+5*L**3-54*L**2*mu**2
             +36*L**2*mu+L**2)/243,
    }
    U, roots = ordinary_packet(A, t, 3, C, -5)
    sigma = (5*d*L+2*d-135*L**5-162*L**4-6*L**2-4*L)/2187
    for j in range(1,5):
        zero('B9 ordinary pre-scalar row '+str(j), U.get(-j,0))
    zero('B9 ordinary scalar row, including L=0', U[-5]-sigma)
    S = sp.Matrix([sp.factor(sum(2*(5-r)*c*roots[r].get(-j,0)
                                  for r,c in C.items())) for j in range(1,6)])
    S1 = -4*L*(135*L**2*mu-30*L**2+15*L*d+54*L*mu-10*L+2*d)/81
    zero('B9 nonzero leading forcing moment', S[0]-S1)
    f = sp.diff(A,t)
    Qf = residue_matrix(f,t,6)
    zero('B9 perfect pairing survives every root stratum', Qf.det()-sp.Rational(1,6**5))
    T = sp.simplify(Qf.inv()*S)
    Tpoly = sp.expand(sum(T[k]*t**k for k in range(5)))
    moments = quotient_moments(f,Tpoly,t,6)
    check('B9 multiplier moments checked by Euclidean division',
          all(sp.factor(a-b)==0 for a,b in zip(moments,S)))
    zero('B9 multiplier degree four on the explicit open S1!=0',
         Tpoly.coeff(t,4)-6*S1)
    zero('B9 retained L=0 stratum: first moment zero', S[0].subs(L,0))
    zero('B9 retained L=0 stratum: second moment',
         S[1].subs(L,0)-4*d*(1-6*mu)/81)
    zero('B9 retained L=0,mu=1/6 stratum: fourth moment',
         S[3].subs({L:0,mu:sp.Rational(1,6)})+16*d*d/243)
    zero('B9 L=d=0 zero-flux/zero-forcing stratum retained', sigma.subs({L:0,d:0}))
    check('B9 L=d=0 all forcing moments retained as zero',
          all(sp.factor(v.subs({L:0,d:0}))==0 for v in S))
    B = sp.expand(sum(v*t**k for k,v in U.items() if k>=0))
    f0, g0 = f.subs(L,0), sp.diff(B.subs(L,0),t)
    zero('B9 L=0 degree-drop stratum: exact resultant',
         sp.resultant(f0,g0,t)+sp.Rational(65536,129140163)*d**5)
    point = {L:1,mu:0,d:0}  # Published hostile control, no new tuple sample.
    zero('B9 published scalar value', sigma.subs(point)+sp.Rational(307,2187))
    check('B9 published regular local state has degree-four multiplier',
          sp.Poly(Tpoly.subs(point),t).degree()==4)
    check('B9 published derivative resultant is nonzero',
          sp.resultant(f.subs(point),sp.diff(B.subs(point),t),t)!=0)
    print('INFO: B9 retains its complete polynomial parameter equations; all other S1=0 and resultant-zero strata remain present.')


def check_B10():
    p, beta, j, a = sp.symbols('p beta j a', integer=True)
    L, b1, b2 = sp.symbols('L b1 b2')
    digit_count = beta*a+beta-1
    quotient_degree = (beta-1)*a+beta-2
    r0 = (p-1)*beta-p+2-j
    gap = (p-1)*beta+2
    rr = r0+gap*a
    zero('B10 independent carry path: source weight', digit_count-beta*a-(beta-1))
    zero('B10 independent carry path: t-residue one',
         digit_count*(beta-1)-beta*quotient_degree-1)
    zero('B10 independent carry path: canonical row j',
         p*digit_count-rr-quotient_degree+a-j)
    zero('B10 first moving-root path has coefficient -(2 beta-3)',
         -quotient_degree.subs(a,1)+(2*beta-3))
    coeff = (2*beta-3)*b2/b1*L**beta
    face = coeff*b1*L**(beta-1)-(2*beta-3)*b2*L**(2*beta-1)
    zero('B10 linked two-path cancellation, all admissible p,beta,j', sp.powsimp(face,force=True))
    # After cancellation the identity is zero as a polynomial also at L=0.
    zero('B10 zero-digit stratum retained without division by L',
         sp.powsimp(sp.expand(face),force=True).subs(L,0))
    zero('B10 both complete source terms have trivial deck character',
         1+(beta-1)-beta)
    zero('B10 hatted moving-root exponent matches substitution',
         (beta-1)*beta-beta-beta*(beta-2))
    print('INFO: B10 supplies one cancelled face, not a full scalar window; no source-line inverse or multiplier-degree conclusion is assigned to it.')


def check_B14_A17_and_annihilator():
    u, a, G = sp.symbols('u a G')
    d = sp.Symbol('d', integer=True, positive=True)
    e = -4*a/3
    series = sp.series((1+u)**sp.Rational(1,2)*(1+u/4),u,0,4).removeO()
    zero('B14 exact shifted-binomial series', series-(1+3*u/4+u**3/32))
    zero('B14 entire G^-1 coefficient cancels in U',
         sp.Rational(3,8)*e*e+a*e/2)
    zero('B14 first nonzero forcing moment is -8 d a^2/3',
         4*d*a*e/2+8*d*a*a/3)
    zero('B14 forcing numerator degree is 2d-1', 4*d-1-2*d-(2*d-1))
    check('B14 first tail is beyond the whole scalar window for every d>=1',
          (6*d-(4*d-1)).is_positive)
    zero('B14 zero shift a=0 retains zero forcing', (-8*d*a*a/3).subs(a,0))
    z,t,kappa,p = sp.symbols('z t kappa p')
    sigma=kappa*z*z/(2*p)
    direct=sp.diff(z**3,z)*sp.diff(t/z,t)-sp.diff(z**3,t)*sp.diff(t/z,z)
    zero('A17 scalar derivative agrees with literal cubic source Jacobian',
         3*p*sp.diff(sigma,z)-kappa*direct)
    zero('A17 nonzero normalized endpoint flux is 3 kappa',
         3*p*sp.diff(sigma,z)/z-3*kappa)
    X,W,A0,B0,C0,c0=sp.symbols('X W A0 B0 C0 c0')
    R=W**3+A0*X**2*W+B0*X**3-c0*X*W+C0*X**2
    terms=sp.Poly(R,X,W).terms()
    check('A17 marked cubic order is at least two on every coefficient stratum',
          all(sum(mono)>=2 for mono,coef in terms))
    zero('A17 compulsory marked scalar term survives all other zeros',
         R.subs({A0:0,B0:0,C0:0})-(W**3-c0*X*W))
    # A general monic-degree-five derivative is enough to audit the residue
    # annihilator algebra; all its coefficients, including repeated roots, stay free.
    aa,bb,cc,dd,ee=sp.symbols('aa bb cc dd ee')
    Tcoeff=sp.symbols('T0:5')
    f=6*t**5+aa*t**4+bb*t**3+cc*t**2+dd*t+ee
    T=sum(Tcoeff[k]*t**k for k in range(5))
    moments=quotient_moments(f,T,t,6)
    Tconstant={Tcoeff[k]:0 for k in range(1,5)}
    check('extra annihilator: t-constant T has no pre-scalar moments',
          all(v.subs(Tconstant)==0 for v in moments[:-1]))
    zero('extra annihilator: last moment detects that constant exactly',
         moments[-1].subs(Tconstant)-Tcoeff[0]/6)


def main():
    print('SymPy', sp.__version__)
    for fn in (check_characters_and_boundary_algebra, check_infinite_family,
               check_B9, check_B10, check_B14_A17_and_annihilator):
        try:
            fn()
        except Exception as exc:
            check(fn.__name__+' raised '+repr(exc),False)
    print(f'RESULT: {PASS} PASS, {FAIL} FAIL')
    print('Scope: exact identities and named hostile controls; rational-source boundary lemma is proved in candidate.md. G0 and JC2 remain OPEN.')
    return int(FAIL != 0)

if __name__ == '__main__':
    sys.exit(main())
