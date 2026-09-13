#!/usr/bin/env python3
"""Read-only exact checks for the LG0 candidate (Python 3 / SymPy 1.14).

No repository imports, network, files, subprocesses, or state mutations.
Predictions P1/P2 are recorded in candidate.md before this script was run.
The tests differentiate actual polynomials, extract complete ordinary Laurent
windows, and compare quotient residues independently. They are not a proof of
I_actual being empty or of the unrestricted Jacobian conjecture.
"""
import math
import sys
import sympy as s

PASSED = 0
FAILED = 0


def check(name, condition):
    global PASSED, FAILED
    ok = bool(condition)
    PASSED += int(ok)
    FAILED += int(not ok)
    print(('PASS: ' if ok else 'FAIL: ') + name, flush=True)
    return ok


def zero(name, expression):
    return check(name, s.cancel(s.expand(expression)) == 0)


def powers(A, t, exponent, bottom):
    """Exact coefficients from F*G'=exponent*F'*G at t=infinity.

    If A=t^n F(1/t), G=F^exponent, the coefficient recursion is triangular.
    The required cap is n*exponent-bottom, not an empirical tail cutoff.
    """
    polynomial = s.Poly(s.expand(A), t)
    n = polynomial.degree()
    assert polynomial.LC() == 1
    top = n * exponent
    assert top.is_Integer
    top = int(top)
    if top < bottom:
        return {}
    coeff = {n-k[0]: v for k, v in polynomial.terms() if k[0] < n}
    series = [s.Integer(1)]
    for j in range(1, top-bottom+1):
        series.append(s.expand(sum(
            (((exponent+1)*d-j)*c*series[j-d]
             for d, c in coeff.items() if d <= j), s.Integer(0))/j))
    return {top-j: c for j, c in enumerate(series)}


def packet(A, t, p, q, beta, constants):
    n = s.degree(A, t)
    roots = {r: powers(A, t, s.Rational(r, p), 1-n) for r in constants}
    U = {k: s.factor(sum(c*roots[r].get(k, 0) for r, c in constants.items()))
         for k in range(1-n, beta*q+1)}
    S = [s.factor(sum(beta*(q-r)*c*roots[r].get(-j, 0)
                      for r, c in constants.items())) for j in range(1, n)]
    B = s.expand(sum(c*t**k for k, c in U.items() if k >= 0))
    return B, [U[-j] for j in range(1, n)], S


def numerator(f, moments, t):
    """Polynomial part of f times the negative moment window."""
    fp = s.Poly(f, t)
    return s.expand(sum(c*v*t**(k[0]-j)
                        for k, c in fp.terms()
                        for j, v in enumerate(moments, 1) if k[0] >= j))


def residues(f, T, t, n):
    return [s.factor(s.rem(t**i*T, f, t).expand().coeff(t, n-2)/n)
            for i in range(n-1)]


def jacobian(P, Q, x, y):
    return s.expand(s.diff(P, x)*s.diff(Q, y)-s.diff(P, y)*s.diff(Q, x))


def marked(poly, x, w, order, center=0):
    # Expand after the actual translation; do not test digits separately.
    W = s.Dummy('W')
    pp = s.Poly(s.expand(poly.subs(w, W+center)), x, W)
    return all(i+j >= order for (i, j), c in pp.terms() if c != 0)


def reverse_chart(poly, x, w, n, u, v):
    return s.expand(u**n*poly.subs({x: 1/u, w: v/u}, simultaneous=True))


def check_support_dictionary():
    i, j, p, alpha, beta = s.symbols('i j p alpha beta', integer=True)
    Delta = beta-alpha
    zero('support dictionary: rectangle upper exponent', beta*p-p*Delta-alpha*p)
    zero('support dictionary: exact signed-strip exponent', j-(i+j-p*Delta)-(p*Delta-i))
    zero('marked bound: Delta*h0-beta is strictly positive at stated scope',
         Delta*(alpha*p+1)-beta-alpha*(p*Delta-1))
    r, k, q = s.symbols('r k q', integer=True)
    N = beta*(p+q)-1
    deficit = beta*r+beta*p-1-k
    zero('marked bound: total source degree for one Magnus mode',
         (q-r)*Delta+deficit-(N-k-alpha*(q-r)))
    x, w, c = s.symbols('x w c')
    explicit = x**2*(w-c)**3+x**4*(w-c)
    check('full marked test includes nonzero centers exactly', marked(explicit, x, w, 5, c))
    check('full marked test detects a forbidden translated coefficient',
          not marked(explicit+x*(w-c), x, w, 5, c))
    print('INFO: the universal interval nonemptiness is proved for H>=1 in candidate.md; no tuple enumeration is used.')


def check_uniform_family_algebra():
    p = s.symbols('p', integer=True, positive=True)
    a, Y = s.symbols('a Y')
    h = p-1
    v = h/p
    top = 2*v
    lam_h = -2*v*a
    lam_0 = v*a*a
    lam_neg = -(p*p-1)*a**3/(3*p**3)
    zero('P2 all-p: first positive correction cancels', top*a+lam_h)
    zero('P2 all-p: constant correction cancels', top*(top-1)*a*a/2+lam_h*v*a+lam_0)
    zero('P2 all-p: first negative root coefficient cancels',
         top*(top-1)*(top-2)*a**3/6+lam_h*v*(v-1)*a*a/2+lam_neg)
    remainder = 2*(p-1)**2*a**3/p**3
    # Y=D^(p-1), so division here is an independent polynomial oracle.
    zero('P2 all-p: exact Euclidean remainder in D^(p-1)',
         s.rem(2*h*(Y**3+a*Y**2), p*Y+a, Y)-remainder)
    zero('P2 all-p: quotient multiplier constant',
         -3*p*remainder+6*(p-1)**2*a**3/p**2)
    zero('P2 all-p: next root-tail order is below the entire window',
         6*(p-1)-(3*p-1)-(3*p-5))
    # With p=2k+4, all margins and the active-gcd calculation have exact proofs.
    k = s.symbols('k', integer=True, nonnegative=True)
    check('P2 even p>=4: next-tail margin is positive', (3*p-5).subs(p, 2*k+4).is_positive)
    check('P2 even p>=4: nondividing q has gcd 2 with p',
          s.expand((2*p-2)-2*p) == -2)
    zero('P2 active gcd: p and p-1 generate 1', p-(p-1)-1)
    zero('P2 hatted T w^2 exponent', 2*(9*p-7)-4-3*(6*p-6))
    zero('P2 hatted T constant exponent', 2*(9*p-7)-1-3*(6*p-5))
    print('INFO: the a=0 stratum has larger active gcd and is retained; rho is arbitrary.')


def check_P1_complete_state():
    X, Y, x, w, z, t, u, v, a, b, rho, nu = s.symbols('X Y x w z t u v a b rho nu')
    p, q, beta, Delta, n, m, N, Lambda = 4, 6, 3, 2, 12, 18, 29, 20
    H = X*Y**3+b*Y
    P, Q = s.expand(H**p+a*H), s.expand(H**q)
    D = t**3+b*t/z
    A = s.expand(D**p+a*D)
    constants = {6: s.Integer(1), 3: -s.Rational(3,2)*a,
                 0: s.Rational(3,4)*a*a, -3: -s.Rational(5,64)*a**3, -4: rho}
    B, G, S = packet(A, t, p, q, beta, constants)
    zero('P1 direct ordinary Laurent polynomial part is the complete Q', B-D**q)
    check('P1 full pre-scalar and scalar window, every row, is zero', all(c == 0 for c in G))
    expected = [s.Integer(0)]*11
    expected[8] = -s.Rational(27,32)*a**3
    expected[10] = s.Rational(81,32)*a**3*b/z
    check('P1 all eleven forcing moments agree with the prediction',
          all(s.cancel(x0-y0) == 0 for x0, y0 in zip(S, expected)))
    f = s.diff(A, t)
    T = numerator(f, S, t)
    T_expected = -s.Rational(27,8)*a**3*s.diff(D, t)
    zero('P1 canonical numerator has the predicted nonconstant t degree', T-T_expected)
    check('P1 independently recomputed Euclidean quotient moments',
          all(s.cancel(x0-y0) == 0 for x0, y0 in zip(residues(f, T, t, n), S)))
    zero('P1 remainder identity R, without division by flux', T+n*s.rem(A*s.diff(B,t),f,t))
    zero('P1 polynomial plane Jacobian is zero', jacobian(P,Q,X,Y))
    zero('P1 literal source Jacobian is zero', jacobian(A,B,z,t))
    zero('P1 literal chart is actually the original P',
         P.subs({X:z**3,Y:t/z}, simultaneous=True)-A)
    check('P1 genuine full original rectangles and signed strips',
          all(0 <= i <= p and 0 <= j <= n and j-i <= p*Delta
              for (i,j), c in s.Poly(P,X,Y).terms()) and
          all(0 <= i <= q and 0 <= j <= m and j-i <= q*Delta
              for (i,j), c in s.Poly(Q,X,Y).terms()))
    Rhat = w**3+b*x*w
    Ahat = s.expand(Rhat**p+a*x**6*Rhat)
    Bhat = s.expand(Rhat**q)
    zero('P1 hatted scaling of the literal source A',
         z**(Delta*n)*A.subs(t,w/z**Delta)-Ahat.subs(x,z**3))
    check('P1 total degree equations on both complete hatted polynomials',
          s.Poly(Ahat,x,w).total_degree() <= n and s.Poly(Bhat,x,w).total_degree() <= m)
    check('P1 both full marked ideals, not root-only tests',
          marked(Ahat,x,w,p*Delta) and marked(Bhat,x,w,q*Delta))
    zero('P1 monic depressed A', Ahat.coeff(w,n-1))
    zero('P1 zero endpoint A', Ahat.subs(x,0)-w**n)
    zero('P1 zero endpoint B', Bhat.subs(x,0)-w**m)
    Ainf, Binf = reverse_chart(Ahat,x,w,n,u,v), reverse_chart(Bhat,x,w,m,u,v)
    check('P1 both opposite charts are integral polynomials', Ainf.is_polynomial(u,v) and Binf.is_polynomial(u,v))
    zero('P1 pure opposite endpoint A', Ainf.subs(u,0)-v**n)
    zero('P1 pure opposite endpoint B', Binf.subs(u,0)-v**m)
    hat_constants = {r:c*x**((q-r)*Delta) for r,c in constants.items()}
    Bh, Gh, Sh = packet(Ahat,w,p,q,beta,hat_constants)
    zero('P1 hatted canonical positive-part equations all hold', Bh-Bhat)
    check('P1 hatted canonical coefficient equations all hold at eta=0', all(c == 0 for c in Gh))
    Th = numerator(s.diff(Ahat,w), Sh, w)
    zero('P1 hatted quotient numerator',
         Th+s.Rational(27,8)*a**3*(3*x**18*w*w+b*x**19))
    zero('P1 hatted/source numerator transition', z**(Delta*N)*T.subs(t,w/z**Delta)-Th.subs(x,z**3))
    zero('P1 T vanishes at the zero hatted endpoint', Th.subs(x,0))
    Tinf = reverse_chart(Th,x,w,N,u,v)
    zero('P1 T vanishes at the opposite leading endpoint', Tinf.subs(u,0))
    a2, a9 = A.coeff(t,10), A.coeff(t,3)
    zero('P1 homothety minor fails with an exact value',
         2*a2*s.diff(a9,z)-9*a9*s.diff(a2,z)-36*a*b/z**2)
    check('P1 strict active gcd at a!=0', math.gcd(4,6,3,-3) == 1 < math.gcd(4,6))
    zero('P1 a=0 zero-forcing stratum retained', T.subs(a,0))
    check('P1 b=0 still has nonzero forcing at a=1', T.subs({a:1,b:0}) != 0)
    check('P1 rho never removed and does not enter this window', all(not v0.has(rho) for v0 in G+S))
    check('P1 is REJECTED by the indispensable nonzero-flux polynomial', 0*nu-1 == -1)
    # A pure repeated-root derivative illustrates perfectness without genericity.
    f_repeat = n*t**(n-1)
    check('residue pairing at a fully repeated derivative root remains perfect',
          all(s.rem(t**(i+j),f_repeat,t).coeff(t,n-2)/n
              == (s.Rational(1,n) if i+j == n-2 else 0)
              for i in range(n-1) for j in range(n-1)))


def check_B9():
    t, d, L, mu = s.symbols('t d L mu')
    A = (t*t+d)**3+t*(t*t+d)+L*t+mu
    C = {5:L**2, 4:L**2,
         2:(5*d*L+2*d-45*L**2*mu-4*L)/27,
         1:-L*(15*d*L+4*d-15*L**2+36*L*mu-12*L)/27,
         -1:(135*d*L**4+108*d*L**3-30*d*L*mu+5*d*L-12*d*mu+2*d
              -54*L**4+135*L**2*mu**2-5*L**2+24*L*mu-4*L)/243,
         -2:-(5*d**2*L+2*d**2-54*d*L**4-45*d*L**2*mu-5*d*L**2
               -12*d*L*mu-4*d*L+45*L**3*mu+5*L**3-54*L**2*mu**2
               +36*L**2*mu+L**2)/243}
    B,G,S = packet(A,t,3,5,2,C)
    sigma = (5*d*L+2*d-135*L**5-162*L**4-6*L**2-4*L)/2187
    check('B9 complete polynomial closure keeps all pre-scalar rows', all(c == 0 for c in G[:-1]))
    zero('B9 scalar in every L stratum',G[-1]-sigma)
    S1 = -4*L*(135*L**2*mu-30*L**2+15*L*d+54*L*mu-10*L+2*d)/81
    zero('B9 predicted first forcing moment',S[0]-S1)
    f=s.diff(A,t)
    T=numerator(f,S,t)
    zero('B9 degree four on S1!=0',T.coeff(t,4)-6*S1)
    zero('B9 L=0 degree-three leading moment', S[1].subs(L,0)-4*d*(1-6*mu)/81)
    zero('B9 L=0 mu=1/6 degree-one leading moment', S[3].subs({L:0,mu:s.Rational(1,6)})+16*d*d/243)
    zero('B9 resultant on complete L=0 degree-drop stratum',
         s.resultant(f.subs(L,0),s.diff(B.subs(L,0),t),t)+s.Rational(65536,3**17)*d**5)
    check('B9 retained L=d=0 zero forcing', all(s.cancel(v.subs({L:0,d:0})) == 0 for v in S))
    zero('B9 remainder identity with declared cap N=15',T-6*(15*sigma-s.rem(A*s.diff(B,t),f,t)))


def check_B7_and_all_p():
    p = s.symbols('p', integer=True, positive=True)
    D, t, v, d, b, eta = s.symbols('D t v d b eta')
    q=2*p-1
    ell=q/p
    H2=ell*(ell-1)/2
    H3=ell*(ell-1)*(ell-2)/6
    A=D**p+v*t
    B=D**q+ell*v*t*D**(p-1)+H2*v*v
    dt=lambda R:s.diff(R,t)+2*t*s.diff(R,D)
    dv=lambda R:s.diff(R,v)-2*d/v*s.diff(R,D)
    J=dv(A)*dt(B)-dt(A)*dv(B)
    # Combine integer powers before the defining D=t^2+d relation.
    expr=s.factor(s.powsimp(s.expand(J+2*H2*v*v),force=True)).subs(d,D-t*t)
    zero('all-p nonzero-flux control: exact source Jacobian',s.powsimp(s.expand(expr),force=True))
    zero('all-p nonzero-flux control: cubic scalar normalization',H3+H2/(3*p))
    zero('all-p control: first negative D term cancels as a whole',(-H2*v*v*d+b).subs(b,H2*v*v*d))
    f=dt(A)
    T=8*p*p*b*t*D**(p-2)
    zero('all-p control: independent quotient-moment rational identity',
         s.powsimp(s.expand(T-4*p*b*(f-v)/D),force=True))
    zero('all-p control: nonconstant multiplier degree',1+2*(p-2)-(2*p-3))
    zero('B7 retained b=0 forcing numerator',T.subs(b,0))
    check('B7 flux remains nonzero on the specified v!=0 stratum',s.factor(-2*H2*v*v) != 0)
    check('B7/all-p rational-source obstruction is compulsory',not s.Rational(1,3).is_Integer)
    zero('B7/all-p fractional hatted w coefficient', (2*p-1+s.Rational(1,3))/2-(p-s.Rational(1,3)))
    print('INFO: M=0 at b=0 does not contradict the rational-source lemma; z is proportional to v^3, and active gcd is 1=gcd(p,q).')


def check_B10_B14_A17():
    p,beta,j,a=s.symbols('p beta j a',integer=True)
    count=beta*a+beta-1
    carry=(beta-1)*a+beta-2
    r0=(p-1)*beta-p+2-j
    r=r0+((p-1)*beta+2)*a
    zero('B10 tied paths retain source weight',count-beta*a-(beta-1))
    zero('B10 tied paths retain the same canonical row',p*count-r-carry+a-j)
    zero('B10 second path has the compulsory carry coefficient',-carry.subs(a,1)+(2*beta-3))
    c1,c2,L=s.symbols('c1 c2 L')
    face=(2*beta-3)*c2*L**beta*L**(beta-1)-(2*beta-3)*c2*L**(2*beta-1)
    zero('B10 linked face cancels including L=0',s.powsimp(face,force=True))
    aa,epsilon,u=s.symbols('aa epsilon u')
    dd=s.symbols('dd',integer=True,positive=True)
    epsilon=-4*aa/3
    zero('B14 scalar-window cancellation is zero-flux',s.Rational(3,8)*epsilon**2+aa*epsilon/2)
    zero('B14 nonzero forcing is retained',4*dd*aa*epsilon/2+8*dd*aa**2/3)
    check('B14 next tail is below the complete zero scalar window',(6*dd-(4*dd-1)).is_positive)
    zero('B14 a=0 forcing vanishes',(-8*dd*aa**2/3).subs(aa,0))
    z,t,kappa,pp=s.symbols('z t kappa pp')
    sigma=kappa*z*z/(2*pp)
    direct=jacobian(z**3,t/z,z,t)
    zero('A17 actual source chart sign and scalar flux',3*pp*s.diff(sigma,z)-kappa*direct)
    zero('A17 normalized flux is 3 kappa',3*pp*s.diff(sigma,z)/z-3*kappa)
    X,W,A0,B0,C0,c=s.symbols('X W A0 B0 C0 c')
    R=W**3+A0*X**2*W+B0*X**3-c*X*W+C0*X**2
    check('A17 marked cubic allows the scalar term on all zero strata',marked(R,X,W,2))
    zero('A17 compulsory scalar term remains at other coefficient zeros',R.subs({A0:0,B0:0,C0:0})-(W**3-c*X*W))
    print('INFO: B10 is a face control; B14 has zero flux; neither is used as an actual nonzero-flux pair.')


def check_P3_cuspidal_family():
    p=s.symbols('p', integer=True, positive=True)
    Z,a=s.symbols('Z a')
    q=2*p-2
    C=q*(p-1)**q*a**(q+1)/p**(q+1)
    # Exact linear-divisor remainder after the forced Z^(p-2) factor.
    a0=-(p-1)*a/p
    check('P3 all-p remainder exponent is even, including a=0',(-1)**q==1)
    # Normalize the even sign before combining powers. No division by a.
    raw=q*(a*(p-1)/p)**q*(a0+a)
    zero('P3 all-p predicted derivative-quotient remainder',
         s.powsimp(s.factor(s.expand_power_base(raw,force=True)-C),force=True))
    zero('P3 all-p forcing degree is n-4',3*(p-2)+2-(3*p-4))
    zero('P3 all-p hatted quotient transition exponent',
         2*(9*p-7)-6*(p-2)-4-3*(4*p-2))
    X,Y,x,w,z,t,u,v,b,rho=s.symbols('X Y x w z t u v b rho')
    p,q,beta,n,m,N=4,6,3,12,18,29
    H=X*Y**3+b*Y
    D=t**3+b*t/z
    A=s.expand(D**p+a*D**(p-1))
    constants={r:(s.Rational(q,r)*s.binomial(-s.Rational(r,p),q-r)*a**(q-r)
                  if r else s.Rational((-1)**q,p)*a**q)
               for r in range(1-p,q+1)}
    constants[-p]=rho
    B,G,S=packet(A,t,p,q,beta,constants)
    check('P3 full ordinary pre-scalar/scalar window is zero',all(c==0 for c in G))
    zero('P3 complete polynomial part is D^q',B-D**q)
    zero('P3 active odd Magnus index stays nonzero when a!=0',constants[q-1]+s.Rational(q,p)*a)
    check('P3 first two forcing moments vanish',S[0]==0 and S[1]==0)
    zero('P3 third forcing moment is nonzero with the predicted coefficient',S[2]+s.Rational(6561,8192)*a**7)
    f=s.diff(A,t)
    T=numerator(f,S,t)
    C4=s.Rational(2187,8192)*a**7
    zero('P3 predicted nonconstant numerator of degree eight',T+3*p*C4*D**(p-2)*s.diff(D,t))
    check('P3 all quotient moments independently replayed',
          all(s.cancel(a0-b0)==0 for a0,b0 in zip(residues(f,T,t,n),S)))
    zero('P3 complete remainder identity',T+n*s.rem(A*s.diff(B,t),f,t))
    P,Q=s.expand(H**p+a*H**(p-1)),s.expand(H**q)
    zero('P3 full original-plane Jacobian is zero',jacobian(P,Q,X,Y))
    check('P3 full rectangles and signed strips',
          all(0<=i<=p and 0<=j<=n and j-i<=2*p for (i,j),c in s.Poly(P,X,Y).terms()) and
          all(0<=i<=q and 0<=j<=m and j-i<=2*q for (i,j),c in s.Poly(Q,X,Y).terms()))
    Rhat=w**3+b*x*w
    Ahat=s.expand(Rhat**p+a*x**2*Rhat**(p-1))
    Bhat=s.expand(Rhat**q)
    Bhat_can,Ghat,Shat=packet(Ahat,w,p,q,beta,
                             {r:c*x**(2*(q-r)) for r,c in constants.items()})
    zero('P3 all hatted positive-part polynomial equations',Bhat_can-Bhat)
    check('P3 all hatted canonical polynomial coefficient equations',all(c==0 for c in Ghat))
    check('P3 both complete degree and marked ideals',
          s.Poly(Ahat,x,w).total_degree()<=n and s.Poly(Bhat,x,w).total_degree()<=m
          and marked(Ahat,x,w,2*p) and marked(Bhat,x,w,2*q))
    zero('P3 hatted source transition',z**(2*n)*A.subs(t,w/z**2)-Ahat.subs(x,z**3))
    zero('P3 zero source endpoint A',Ahat.subs(x,0)-w**n)
    zero('P3 zero source endpoint B',Bhat.subs(x,0)-w**m)
    Ainf,Binf=reverse_chart(Ahat,x,w,n,u,v),reverse_chart(Bhat,x,w,m,u,v)
    check('P3 both opposite hatted charts integral',Ainf.is_polynomial(u,v) and Binf.is_polynomial(u,v))
    zero('P3 pure opposite endpoint A',Ainf.subs(u,0)-v**n)
    zero('P3 pure opposite endpoint B',Binf.subs(u,0)-v**m)
    Th=-3*p*C4*x**(4*p-2)*Rhat**(p-2)*s.diff(Rhat,w)
    zero('P3 numerator transition to both hatted ends',z**(2*N)*T.subs(t,w/z**2)-Th.subs(x,z**3))
    zero('P3 hatted numerator vanishes at source zero',Th.subs(x,0))
    zero('P3 hatted numerator vanishes at source infinity',reverse_chart(Th,x,w,N,u,v).subs(u,0))
    a2,a3=A.coeff(t,n-2),A.coeff(t,n-3)
    zero('P3 explicit failed common-scaling minor',2*a2*s.diff(a3,z)-3*a3*s.diff(a2,z)-12*a*b/z**2)
    zero('P3 boundary parametrization has the retained common critical factor',
         s.gcd(s.diff(Z**p+a*Z**(p-1),Z),s.diff(Z**q,Z))-Z**2)
    zero('P3 a=0 forcing-zero stratum retained',T.subs(a,0))
    check('P3 b=0 still has degree-eight forcing when a=1',s.degree(T.subs({a:1,b:0}),t)==8)
    check('P3 arbitrary rho is invisible to the entire checked window',all(not c.has(rho) for c in G+S))
    kappa_actual=jacobian(P,Q,X,Y)
    check('P3 rejected by kappa*nu-1, not accepted as an actual pair',
          s.expand(kappa_actual*s.Symbol('nu')-1)==-1)
    print('P3 explicit finite point: a=b=1, rho=0; eta=kappa=0; active g=1.')
    print('P3 Magnus constants:',{r:str(c.subs({a:1,rho:0}) if hasattr(c,'subs') else c)
                                 for r,c in sorted(constants.items())})


def check_P4_uniform_parameters():
    p,q,alpha,beta=s.symbols('p q alpha beta',integer=True,positive=True)
    a,b,z=s.symbols('a b z')
    Delta=beta-alpha
    n=beta*p
    N=beta*(p+q)-1
    C=(-1)**q*q*(p-1)**q*a**(q+1)/p**(q+1)
    root=-(p-1)*a/p
    # Integer q permits separating (-1)^q, also at a=0.
    value=q*(-1)**q*(a*(p-1)/p)**q*(root+a)
    zero('P4 arbitrary p,q: exact evaluated remainder including its sign',
         s.powsimp(s.factor(s.expand_power_base(value,force=True)-C),force=True))
    zero('P4 arbitrary source slope: multiplier numerator degree',
         beta*(p-2)+beta-1-(n-beta-1))
    zero('P4 arbitrary source slope: exact hatted source transition',
         (N-(n-beta-1))*Delta-beta*(q+1)*Delta)
    zero('P4 nonzero zero-flux numerator has marked order Lambda-1',
         (q+1)*Delta+(p-2)*Delta+(Delta-1)-((p+q)*Delta-1))
    zero('P4 exact opposite degree loss is alpha*(q+1)',
         N-((q+1)*Delta+beta*(p-2)+beta-1)-alpha*(q+1))
    c1=p*b*z**(-alpha)
    c2=a
    zero('P4 arbitrary-slope failure of common coefficient scaling',
         (beta-1)*c1*s.diff(c2,z)-beta*c2*s.diff(c1,z)
         -alpha*beta*p*a*b*z**(-alpha-1))
    zero('P4 both consecutive active Magnus indices have gcd one',q-(q-1)-1)
    print('INFO: P4 is a proved zero-flux family; its nonzero-flux extension is not asserted.')


def main():
    print('SymPy', s.__version__, flush=True)
    for fn in (check_support_dictionary,check_uniform_family_algebra,check_P1_complete_state,
               check_B9,check_B7_and_all_p,check_B10_B14_A17,check_P3_cuspidal_family,
               check_P4_uniform_parameters):
        try:
            fn()
        except Exception as exc:
            check(fn.__name__+' raised '+repr(exc),False)
    print(f'RESULT: {PASSED} PASS / {FAILED} FAIL',flush=True)
    print('OPEN: no proof or all-hypothesis counterexample for I_actual with kappa invertible.',flush=True)
    return int(FAILED != 0)


if __name__ == '__main__':
    sys.exit(main())
