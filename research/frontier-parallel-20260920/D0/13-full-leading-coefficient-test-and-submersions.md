# D0-13: a full-support leading-coefficient test and exact submersion controls

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, user-assigned D0 continuation.
Novelty: NOVELTY-UNRESOLVED. The root-curve/character-projection mechanism is
credited to the earlier U4/D0-03 framework; the literal full R_n adapter
and consequences below are proved here, not claimed historically new.

Pre-write main: `d98ef466c83b52e9cf5dd1ef390681ccaf93be5e`.
The comparison from a33366bf was read, including the concurrent D0-12
cyclic-field/first-normal-jet note and the new scoped D0-07 Luna review.
Updated AGENTS and workflow instructions were read. No concurrent file is
replaced. Repository integration is performed in the present handoff; the exact remote
commit SHA is recorded in the integration note. No independent execution or
review is claimed.

## 0. Contract and why this is not just another special family

SOURCE: R_n=C[u,q,r]/(q^n-u-u^2r), n>=2, with

    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur.

Let F be ANY literal normal form of positive r-degree M:

    F=sum_(j=0)^M sum_(i=0)^(n-1) f_(j,i)(u) q^i r^j.

Let e be the highest i for which f_(M,i) is nonzero, and set

    N=nM+e,  a(u)=f_(M,e)(u)!=0,
    R(u)=a(u) u^(2N-2M).                              (1)

All lower coefficient polynomials are arbitrary. No hypothesis on a(0),
its root count, its multiplicities, or its degree is made in the main
necessary theorem. In particular, the highest r-coefficient may depend
on BOTH u and q.

CLAIM: a rational mate forces an exact algebraic differential depending
only on the actual leading coefficient (1). This gives root-resonance and
degree-congruence exclusions and, for n=2, an all-degree scalar-leading
no-rational-mate theorem. Passing the test is explicitly NOT sufficient.

The final sections construct rational-coefficient submersions with n+1
leading roots of arbitrarily high multiplicity. They falsify a universal
critical-point generalization of D0/09, but fail the new rational-mate test.
The stronger finite-residue localization is supplied by the companion
12-ramified-modification-residue-obstruction.md.

## 1. Necessary exactness on the actual leading root curve

THEOREM LE. If G in Frac(R_n) satisfies {F,G}=kappa!=0, then

    du/zeta is exact in E=C(u,zeta), zeta^N=R(u).       (2)

The degree [E:C(u)] is not assumed to be N. Equivalently, there exists a
polynomial T(u) in C[u] satisfying

    N R T' - R' T = N R.                              (3)

The equivalence in the last sentence is between exactness in (2) and the
existence of T in (3), not between (3) and existence of a mate of F.

### Proof of the full-source-to-root-curve implication

In the actual field C(u,q), substitute r=(q^n-u)/u^2. Define

    H0(u,q)=sum_(j=0)^M sum_(i=0)^(n-1)
             f_(j,i)(u) u^(2M-2j) q^i (q^n-u)^j.

Then F=H0/u^(2M), and H0 has q-degree N with leading coefficient a(u).
Every lower-j term has q-degree at most nM-1, so this highest coefficient
is literal and cannot be altered by cancellation from those terms.

Let chi^N=u^(2M)/a(u), and introduce an independent formal parameter t.
There is a unique branch with chosen chi of the FULL equation

    F(u,q)=t^(-N),
    q=t^(-1) chi h(t,u), h(0,u)=1,
    h in E[[t]], E=C(u,chi).                          (4)

Indeed multiply H0(u,t^(-1)chi h)-t^(-N)u^(2M) by t^N/u^(2M).
At t=0 the equation is h^N-1=0, with derivative N. Formal recursion is
therefore legal over the stated field, with every original lower coefficient
retained. Set zeta=u^2/chi; then E=C(u,zeta) and zeta^N=R(u).

Substitution (4) embeds C(u,q) into E((t)): a nonzero polynomial denominator
in u,q cannot become zero, since that would make q algebraic over C(u),
whereas F=t^(-N) is transcendental over C(u). Thus the SAME rational mate
would expand as

    Ghat=sum_(l>=l0) g_l(u)t^l, g_l in E.

At fixed t, hence fixed F, the full bracket identity gives

    d_u Ghat = -kappa du/[u^2 F_q]
             = -(kappa/N)t^(N-1) du/zeta + O(t^N).    (5)

To check the factor, F_q=N t^(1-N)/chi+O(t^(2-N)) from (4).
Extracting the coefficient t^(N-1) in (5) proves that du/zeta has the
primitive -N g_(N-1)/kappa in E. No finite-jet completion is promoted to
an exact pair: the assumed full rational G supplies the coefficient.

### Proof of the polynomial certificate equivalence

The root extension E/C(u) is cyclic, possibly of degree less than N.
Project any primitive onto the character of zeta^(-1). That eigenspace is
zeta^(-1)C(u), including the trivial-extension case. A primitive may thus
be chosen T(u)/zeta for T in C(u). Differentiating gives precisely (3).

A finite pole of T at a root alpha of R of multiplicity m would give,
in N T'-(R'/R)T, a leading coefficient -N k-m at a pole of order k+1,
where k>=1 is the pole order of T. This coefficient cannot vanish.
The right side is the constant N. At a point not in R the derivative
likewise supplies the unique highest pole. Hence T has no finite poles,
so T belongs to C[u]. Conversely (3) directly differentiates to
(T/zeta)'=1/zeta. This proves Theorem LE.

## 2. Exact finite tests, including every leading root

Let alpha be a root of R, with multiplicity m_alpha>0. Any T satisfying
(3) must have a SIMPLE root at alpha and obey

    m_alpha != N,
    T'(alpha)=N/(N-m_alpha).                          (6)

Indeed T(alpha)!=0 would produce a simple pole in the divided equation.
A zero of order at least two makes its left side vanish at alpha, whereas
the right side is N. A simple zero gives (6); the resonance m_alpha=N is
impossible.

In particular the zero-root multiplicity is

    m_0=ord_0 a+2N-2M,

and every nonzero root of a keeps its literal multiplicity. No root of a
is divided away as a generic nonvanishing assumption.

If a has at least one NONZERO root, T has at least two distinct roots,
so d=deg T>=2. At infinity the coefficient of u^(d-1) must cancel in
N T'-(R'/R)T=N. Therefore

    deg a+2N-2M=N d,
    deg a == 2M (mod N),
    d=(deg a+2N-2M)/N.                                (7)

Also d is at least the number of distinct roots of R. These are necessary
integer restrictions. If a has only the root zero, the d>=2 argument is
not available and the degree-congruence conclusion is NOT asserted.

For a supplied finite polynomial a, (3), (6), and (7) give finite exact
checks. If (7) holds and a has a nonzero root, (3) can be tested as a
linear system for a polynomial T of the exact displayed degree. Such a
successful finite test only verifies this NECESSARY condition.

## 3. A complete all-degree sector for R_2

COROLLARY R2. Let n=2 and suppose the r-leading coefficient is scalar in q:

    F=a(u) r^M + sum_(j<M, i<2) f_(j,i)(u)q^i r^j,
    M>=1, a(0)!=0.

Then F has NO rational mate, with all degrees unrestricted.

Here e=0, N=2M, and ord_0 R=2N-2M=N, precisely the forbidden root resonance
in (6). This does not require that a be constant, nor any multiplicity
bound on its other roots. It strictly enlarges the scalar-leading n=2
scope beyond the previously monic case.

The a(0)!=0 guard is essential: the rational control F=q^m in section 5
has a leading coefficient vanishing at u=0 and has an actual rational mate.

## 4. Simpler no-mate proof for every ramified monic pullback

In D0-12's family F=psi_b^*H, H has scalar r-leading coefficient a0!=0
and degree M. Then the literal original leading coefficient is

    a(u)=a0 b(u)^(nM),  e=0, N=nM.

For n=2, Corollary R2 applies. For n>2, b is nonconstant with b(0)=1,
so a has a nonzero root. But deg a is a multiple of N, while (7) would
require deg a == 2M mod N, impossible since n>2. Thus Theorem LE also
proves the no-rational-mate conclusion of D0-12 for every n>=2.

This is not counted as a second independent construction exclusion.
D0-12 proves the stronger LOCATION statement: the actual generic time
form has a nonzero residue at a contracted nonzero finite place. The
present coefficient argument supplies a simpler consumer and a more
widely applicable leading-coefficient screen.

A finite recognizer for the psi_b family is also available. If the source
normal form has r-degree M, put c_b=(b^n-1)/u. Under the rational inverse
q=v/b, r=(s-c_b)/b^n, the coefficient of v^i s^k is

    b^(-i-nM) sum_(j=k)^M binom(j,k) f_(j,i)(u)
                            b^(n(M-j))(-c_b)^(j-k).  (8)

Requiring the numerator in (8) to be divisible by b^(i+nM), and checking
that the resulting r-leading coefficient is a nonzero scalar, is an exact
finite source-membership test. It licenses no division at b=0 without
that divisibility. The new full-support test (3) needs no such recognizer.

## 5. Controls proving the endpoint test is not a terminal criterion

RATIONAL-POSITIVE CONTROL. For m>=n write m=nM+e, 0<=e<n. The polynomial
F=q^m has source normal form q^e(u+u^2r)^M, so a=u^(2M), R=u^(2m).
Its root differential is du/u^2 and (3) is solved by T=-u. Moreover

    G0=1/u-1/q^n=r/(1+ur),
    {q,G0}=1,
    {q^m, G0/(m q^(m-1))}=1.                          (9)

This is an actual rational mate, not a polynomial mate. Its denominators
are genuine and it is not a counterexample. It calibrates the sign,
root-extension degree drop, and the zero-at-u=0 exception simultaneously.

EXACT ENDPOINT WITHOUT A MATE. Take n=3,M=1,e=0,

    a=(u-1)^5, R=u^4(u-1)^5,
    T=u(u-1)(3-9u/2).

Direct differentiation gives

    3T'-(4/u+5/(u-1))T=3,

so the root differential is exact. Its degree 5 is 2 modulo N=3, and
both root multiplicities 4 and 5 are nonresonant. This is allowed leading
data, not a rational mate. The actual submersion

    F0=a r+(a-a(0))/u

has no rational mate by the separate parameter-specialization argument
of D0/09. Therefore (2)--(7) must not be relabeled sufficient.

## 6. A rational-coefficient submersion with more than n leading roots

Fix arbitrary integers n>=2 and k>=2. Define the NONZERO rational number
and exact polynomials

    c_n=(-1)^n n^n / 2^(n-1),
    b(u)=(1-u^(n+1)/c_n)^k,
    F_nk=b(u)^n r+(b(u)^n-1)/u+b(u)q.                 (10)

There are exactly n+1 distinct nonzero roots of b. The leading coefficient
b^n has multiplicity nk at every one of them, with no upper bound on k.
All coefficients in (10) are rational, and the polynomial quotient is

    (b^n-1)/u=sum_(j=1)^(nk) binom(nk,j)
                           (-1/c_n)^j u^((n+1)j-1).  (11)

THEOREM SC. F_nk has NO critical point anywhere on X_n=Spec R_n, but has
NO rational Poisson mate. Its native polynomial F_nk(phi_n)/n is likewise
a submersion everywhere on A2 and has no rational Jacobian mate.

### Complete critical-point analysis

On u b!=0 set v=bq. The actual field expression is

    F_nk=v^n/u^2+v-1/u.

Because (u,q)->(u,v) is an invertible local change there, a critical point
would satisfy

    v^(n-1)=-u^2/n,
    v^n=u/2.

Both u and v are nonzero. Thus v=-n/(2u) and

    u^(n+1)=c_n,

which is exactly a root of b, contradicting the chart condition.

At a root alpha of b, use source coordinates u,q (alpha!=0). As k>=2,
b(alpha)=b'(alpha)=0. Direct differentiation of
b^n q^n/u^2+bq-1/u gives

    F_q=0, F_u=1/alpha^2 != 0.

Thus the contracted curves contain no critical point either.

Finally along u=q=0 the tangent relation gives du=0, and

    dF_nk=dq+dr,

which is nonzero. These charts cover all of X_n, proving the submersion
claim. The native map is etale everywhere: for u!=0 use J_xy(u,q)=n u^2;
for u=0 use J_xy(q,r)=n. Therefore its pullback is also a submersion.

The no-rational-mate statement follows from section 4 with H=s+v, or
from D0-12. It is not inferred from a critical point, because none exists.

### Exact nonzero residues for this entire family

Set beta=2/n-2 and theta=(2-n)/(n(n+1)). For every alpha^(n+1)=c_n,
substitution u=alpha z followed by t=z^(n+1) gives

    Res_alpha [u^beta du/b(u)]
      = alpha^(2/n-1) * (-1)^k/(n+1)
                              * binom(theta-1,k-1).  (12)

Here theta<=0, so the generalized binomial coefficient is never zero.
Consequently D0-12's actual time-form residue has a nonzero leading
p=infinity coefficient at EVERY one of these n+1 boundary roots.
For n=2, (12) is exactly -1/3, independent of alpha and k.

For an entirely explicit original-plane instance, n=2,k=2 gives

    P(x,y)=1/2 * [
      (1-x^6/2)^4 (2y+x^2y^2)
      -2x^4+(3/2)x^10-(1/2)x^16+x^22/16
      +(1-x^6/2)^2 x(1+x^2y)
    ].                                               (13)

This exact polynomial is a submersion with no rational mate. It is not
a full polynomial map (P,Q), hence not a Keller counterexample.

## 7. Source transport, concurrent work, and first remaining gap

The native adapter is the finite polynomial phi_n in D0/04 and D0-12.
For all no-rational-mate conclusions here, normalized field trace sends
any hypothetical arbitrary native rational mate to a rational surface mate.
Polynomiality of that trace is not used. Every original P is obtained
by polynomial substitution and the scalar factor 1/n.

The concurrently added `12-cyclic-field-and-first-normal-jet-exclusion.md`
already excludes polynomial mates when the boundary restriction has degree
at most one. Thus its AUTHOR theorem also excludes polynomial mates of
(10). Our submersion family is not claimed as a new surviving polynomial
candidate relative to that note. The genuinely additional statement is
no RATIONAL mate, the exact residue defect, and the full-support test for
arbitrary leading q-character e in sections 1--3.

FIRST REMAINING GAP: functions whose root differential is exact can still
have or fail higher canonical-time obstructions. No theorem makes them all
impossible. In particular the single-root a(u)=u^s stratum can pass the
screen with a rational primitive and nonlinear boundary restriction.
The next packet tests a genuine mixed-character nonlinear family in that
stratum rather than increasing a dense support cap.

## 8. Finite Luna obligations; execution limits

1. Derive N and a from the full normal form without canceling lower rows.
2. Rebuild the field embedding and coefficient extraction (4)--(5), then
   the character projection when the root extension has degree <N.
3. Check every finite-pole stratum of T and the d=1 exception in (7).
4. Replay controls (9), the (3,1,(u-1)^5) certificate, and n=2 resonance.
5. Verify the recognizer (8) and separate it from the broader screen.
6. Independently differentiate (10) in all three source strata; verify
   (11)--(13), especially c_n's sign and the actual native submersion.
7. Review the implication and full source adapter, not merely finite
   coefficient identities. New results remain AUTHOR-PROOF.

Written algebra, live synchronization, and repository integration through the
authorized GitHub connector were performed. Mathematical CAS, repository gate,
Lean, and independent review were NOT run. No new numerical roots, execution
passes, or review receipts are asserted.
