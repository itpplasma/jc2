# R8 Fitting / CI bridge: the `d=3h+1` half-mode identity and scalar compression

**AUTHOR PROOF** for Theorems 1-2 below, unreviewed. The final scalar
common-zero exclusion remains OPEN. Finite scalar unit computations in
Section 4 are **COMPUTATIONAL EVIDENCE** only and are not promoted.

Branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`.
Main base: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Inputs: R8 cubic-resolvent identity and half-band quartic unit on
`worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916`; corrected R5
construction on main. Here `c=mu_3=q(0)` throughout.

    TERMINAL CLAIM: eliminate the remaining low-coordinate support, hence
      prove b in radical(I_d), preferably finite colength.
    ESTABLISHED: exact ten-generator presentation; first-index annihilation
      above 3d/5; exact CI upper-half covers; cubic response factorization.
    FIRST GAP: Theorem 2 reduces the previously unresolved d=3h+1 boundary
      to one scalar common-zero problem. The scalar problem is not yet proved.
    FALSIFIER: failure of the 1/2 linear-c response, an omitted source term
      below weight 4r, or a scalar common zero at one leading root.
    FORBIDDEN: finite unit Groebner checks => all h; positivity of scalar
      kernels => complex variables are positive; ordinary q_d=c rather than
      the proved effective q_d=c/2 at linear order.
    CHECK: `check_r8_d3h1_half_mode.py` derives the response identity from
      the low formal equation and independently checks finite scalar systems.

## 1. Linear source mode is exactly one half of an ordinary q mode

Before the `b` pivot, the descending construction is the coefficientwise
vanishing of

    E0=(k+2D)L^2-3LQ^2+3c*T*LQ+(3/8)Q^4-(3c/4)T*Q^3,       (1)

where `D=t*d/dt`, `T=t^d`, `k=6-8d`, and

    Q=R+c*T.                                                (2)

Fix an arbitrary polynomial R with R(0)=1 and let L0 be the c=0 descended
solution. Differentiate (1) at c=0. The terms arising from Q=R+cT are

    -6 L0 R*T + (3/2) R^3*T,

while the two EXPLICIT c terms contribute

    +3 L0 R*T -(3/4)R^3*T.                                 (3)

Their sum is exactly one half of the ordinary Q-variation. The L-variation
is acted on by the same linearized scalar-pivot operator in both problems.
All R5 pivots are units in the construction range.

**Theorem 1 (half-mode identity).** At every coefficient solved before the
source pivot, the coefficient linear in the source variable c equals one
half of the coefficient obtained by adjoining an ordinary q-mode q_d=c.
The same holds for every residual coefficient whose source-b and mu terms
cannot contribute at linear c order.

Equivalently, in such a window, the complete ordinary-degree-three response
is obtained from the c=0 cubic response by adjoining the EFFECTIVE mode

    q_d^eff=c/2.                                            (4)

Proof. Equation (3) proves the equality of the inhomogeneous terms in the
linearized triangular recurrence. Induction through the scalar unit pivots
proves the statement for every solved L coefficient. Substitution in the
unsolved coefficient equation gives the residual assertion. QED.

As a concrete symbolic corollary, if i,j are ordinary q-mode indices, the
coefficient of `c*q_i*q_j` is one half of the ordinary distinct-mode
coefficient `q_d*q_i*q_j`. The checker derives both independently from (1).
This is not a convention: using c rather than c/2 is wrong.

## 2. Exact compression of the missing `d=3h+1` boundary

Let

    d=3h+1, h>=3, r=2h, u=q_r,

and set only q_i=0 for i<r. Retain

    q_(r+j), 1<=j<=h-1, c,

with the normalized mark q_(d-1)=q_(r+h)=0. Put theta^2=d/3 and use the
cubic-resolvent scalars

    P=12theta^2-6theta, g=6(2theta-1)^2,
    a_j=(r+j)/(P-r-j),
    mu_n=(2r+n+g)/(P-2r-n).                                (5)

All denominators in the range below are scalar units at both roots; the
same inequalities used in the cubic-resolvent theorem apply.

Define normalized section coefficients

    s_0=1,
    s_j=a_j*q_(r+j)/(a_0*u), 1<=j<=h-1,
    s_h=0,
    s_(h+1)=a_(h+1)*(c/2)/(a_0*u),
    s_j=0 for h+2<=j<=2h,                                  (6)

whenever u is used only as homogeneous bookkeeping. Let

    S(z)=sum_(j=0)^(h+1) s_j z^j,
    M(z^n)=mu_n z^n,
    F(z)=S(z) M(S(z)^2).                                   (7)

Let K=(3/2)(a_0)^3. The c=0 cubic-resolvent theorem and Theorem 1 give,
with no omitted higher section coordinate,

    R_(3r+n)=K*u^3*[z^n]F,             3<=n<=2h-1.          (8)

At n=2, 3r+2=2d and the reviewed monic quadratic source term remains:

    R_(2d)=eta_d*c^2+K*u^3*[z^2]F.                         (9)

At n=2h, 3r+2h=4r. Weight support shows that the only ordinary-degree-four
section monomial is u^4. The half-band theorem proves its scalar Gamma_4
is nonzero at both roots. No c^2*q term can occur because its least weight
is 2d+r=8h+2>4r. Hence

    R_(4r)=Gamma_4*u^4+K*u^3*[z^(2h)]F.                    (10)

No b-source term enters (8)-(10). Although b itself has the resonance
weight 2d-1=3r+1, its first possible product with a retained q coefficient
has weight (2d-1)+r=8h+1>4r. The mu1 source starts still later. Thus the
window is complete, not source-truncated.

**Theorem 2 (scalar equivalence on u!=0).** The nonzero-u fiber of the
actual section rows R_(2d),...,R_(4r) is empty if and only if the following
finite scalar system has no solution:

    F_n=0,                         3<=n<=2h-1,
    F_2 + kappa*s_(h+1)^2=0,
    F_(2h)+omega=0,                                      (11)

with the support conditions (6), where

    kappa=8*eta_d/(3*a_0*a_(h+1)^2),
    omega=Gamma_4/K.                                      (12)

Both kappa and omega are scalar units. Indeed (6) gives
`c=2*a_0*u*s_(h+1)/a_(h+1)`; divide (9) by K*u^3 and use homogeneous
scaling to set u=1. Equation (10) gives the last equation. Conversely every
scalar solution reconstructs the section point by (6). QED.

Thus the d=3h+1 problem is no longer an unspecified mixed-coordinate
support question: it is an explicit fractional-linear finite inverse
system whose size grows with h.

## 3. Marked-gap form

Assume s_1!=0. The equations F_n=0 are triangular: the coefficient of the
new s_n is

    mu_0+2mu_n !=0.                                       (13)

Rescale the formal variable so s_1=1 and let p_n(x) be the recursively
unique coefficient s_n with s_2=x and F_n=0 for n>=3. Before the special
mode is reached, the mark s_h=0 is exactly

    p_h(x)=0.                                              (14)

The n=h+1 equation sets s_(h+1)=p_(h+1)(x). Since there is no ordinary
mode at h+2, the next actual equation is

    p_(h+2)(x)=0.                                         (15)

Therefore a sufficient uniform theorem for the s_1!=0 sector is

    gcd(p_h,p_(h+2))=1                                    (16)

for the actual increasing fractional-linear multipliers (5). Numerical
root reconnaissance suggests strict interlacing, but (16) is NOT promoted.
The upstream quadratic-inverse obstruction refutes a different, overly broad
three-term ansatz; it does not refute (16).

If s_1=0 and the source mode is nonzero, the first equation (9) forces an
even-mode response. The z->z^2 decimation makes the forcing linear; the
proved positive-inverse theorem is therefore a promising separate route.
This observation is a proof architecture, not yet a committed exclusion.

## 4. Exact finite evidence, deliberately nonuniform

**COMPUTATIONAL EVIDENCE.** At split good primes, the complete scalar ideal
(11) is the unit ideal for h=3,4,5,6,7 at both checked root factors (using a
split prime for each h). The checker records the prime and root and rebuilds
F directly from (5)-(7). This evidence is used only as a falsifier search.
It is NOT an all-h proof and does not establish characteristic-zero unit ideal
by rank deficiency arguments.

The same reconnaissance found that the scalar inverse polynomials p_h and
p_(h+2) have real simple roots with strict interlacing for both real leading
roots throughout a substantially larger sampled range. This floating-point
observation is intentionally not part of the checker certificate or any
mathematical claim.

## Controls and first gap

The half-mode statement is linear in the source variable; it makes no claim
about c^2*q terms outside the proved weight window. The true q_(d-1)=0 mark
is retained. No free coordinate is inverted in Theorem 1; Theorem 2 states
its u!=0 scope explicitly. The u=0 stratum is not discarded globally and is
handled by the existing high-band/section architecture. Both leading roots
are componentwise. The d=3 exceptional family is outside h>=3.

The exact first gap is (16), together with the s_1=0 decimated sector and
the later recursive low-coordinate descent. Proving (16) would close the
last unsolved congruence class of the current upper-boundary CI cascade; it
would still not by itself settle every lower first index.
