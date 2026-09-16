# Mason-equality residuals force consecutive reduced weights

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note closes the arithmetic ambiguity in note 10's `I=0` branch.  It does
not by itself perform a legal target transformation on the original Keller
pair, but it proves that every equality residual is an exponent-one contact
after the common source root is removed.

## 1. Setup

Use note 10.  Thus

    c*rho'*Y-g*rho*Y'=C*rho,
    c=d0*n,       g=d0*m,
    gcd(m,n)=1,       n>m>=1,                                  (1)

and, with `E=deg rho`, `N=deg Y>1`,

    E=m*L,       N=n*L.                                         (2)

Let `s=deg rad(rho)`.  The primitive rational map

    Psi=rho^n/Y^m                                                (3)

has degree

    d=m*(N-s),                                                   (4)

and the fibre over its finite value at infinity has one point of index `N-1`
plus

    I=d-N+1                                                      (5)

finite unramified points.

Assume the Mason equality branch

    I=0.                                                         (6)

## 2. Consecutive-weight theorem

### Theorem 1

Under (1)-(6),

    n=m+1.                                                       (7)

Moreover `m | (L-1)` and, writing `L=1+m*k`,

    s=E-k=mL-k,
    deg S=N-s=L+k,                                               (8)

where `Y=rad(rho)*S`.

Proof.  From `I=0`,

    m*(N-s)=N-1,

so

    m*s=(m-1)N+1=(m-1)nL+1.                                    (9)

Because `s<=E=mL`,

    (m-1)nL+1 <= m^2 L.

The integer `(m-1)n-m^2` is therefore strictly negative; hence

    (m-1)n <= m^2-1=(m-1)(m+1).

Thus `n<=m+1`.  Since `n>m`, (7) follows.  Insert `n=m+1` into (9):

    s=mL-(L-1)/m.

Integrality of s gives `m|(L-1)`.  Put `L=1+mk`; then (8) follows. QED.

For `m=1`, (9) gives `s=1`; this is the pure one-root branch.  Hence every
genuine multi-root equality residual has `m>=2` and still satisfies (7).

## 3. Exact Catalan form

Write

    rho=R*A,       R=rad(rho),
    A=prod_i (z-alpha_i)^(m_i-1).                              (10)

Then `deg A=E-s=k`.  Since `n=m+1` and `Y=R*S`, cancellation of the common
factor in (3) gives

    Psi=R*A^(m+1)/S^m.                                           (11)

Because the fibre over Lambda contains only infinity, numerator and denominator
of (11) differ by a nonzero constant after scaling:

    R*A^(m+1)-Lambda*S^m=C0,       C0!=0.                        (12)

This is not merely a radical statement; the multiplicity polynomial A is
retained.

Differentiating (12), and using coprimality of numerator and denominator,
shows that equality holds in Mason--Stothers.  More explicitly, if

    e_i=(m+1)m_i-m,                                             (13)

then

    S'=c1*prod_i(z-alpha_i)^(e_i-1),                             (14)

and

    sum_i e_i*prod_(j!=i)(z-alpha_j)
       =c2*S^(m-1).                                              (15)

Indeed the factor on the right of (14) has degree

    sum_i(e_i-1)=d-s=(N-1)-s=deg S-1,

so divisibility from the differentiated equation is equality.  Cancelling it
gives (15).  Thus all critical points of S are among the marked source roots
alpha_i, with their exact multiplicities.

## 4. Exponent-one residual contact

The squarefree reduction of the sourced equation uses the weights

    c-g=d0*(n-m)=d0,
    g=d0*m.                                                       (16)

After dividing by their gcd d0, the residual contact has coprime weights

    (1,m).                                                        (17)

This is the precise sense in which the Mason-equality branch is not part of
the genuinely two-exponent residual core.  Any continuation theorem that is
valid for exponent-one approximate roots may consume (17) directly.

Caution: `(rho,S)` are residual/defect polynomials, not the original target
coordinates `(P,Q)`.  Therefore (17) is NOT by itself permission to apply the
original target shear `Q -> Q-h(P)`.  A legal descent must transport (12) back
through the defect construction, or use it as a marked coefficient
certificate.  Calling (17) a target automorphism without that transport would
be invalid.

## 5. Remaining branch

After this reduction, the genuinely difficult repeated-root residual has

    I>0.                                                         (18)

It therefore has the mixed fibre needed by the reviewed Sol same-fibre
obstruction.  The remaining issue is no longer arithmetic existence of that
fibre; it is retaining a non-symmetric branch through literal polynomial
descent/globalization.  The `I=0` branch has been reduced to the separate
exponent-one transport problem (12)-(17).
