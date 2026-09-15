Route (B), R7-3 — squarefree roots, corrected traces, and degree-sharp controls.

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOFS, UNREVIEWED.**

**Terminal status: OPEN.** This delivery does not exclude the squarefree /
many-point sector, does not prove B16 or (Res_j), and does not promote a
finite-degree computation to an all-degree theorem. Its new results are
simple-root verification bounds and obstruction theorems for proposed
trace/Mason shortcuts, with explicit all-degree non-solutions.

```text
TERMINAL CLAIM: every complete normalized solution with d >= 3 has b = 0,
  at both leading roots and in both m = mu3 strata.
LANE: b*c != 0; D = A when m != 0, D = A/y when m = 0.
ESTABLISHED INPUTS: [R] Lemma 2, [D], [B6] and their independent reviews;
  [A] Theorem 4 and its independent review, at their reviewed scopes.
FIRST GAP: force a nonzero complete residual on the squarefree / many-
  low-multiplicity-root locus. The trace tests below do not supply this.
FALSIFIER: a COMPLETE normalized solution with b*c != 0. The controls
  below are explicitly not such solutions; each omitted condition is named.
FORBIDDEN: differentiating a congruence as if it were a polynomial identity;
  Tr(h)=0 => h=0; complex positivity; dropping source jets, slope equations,
  high rows, a leading root, or m=0; fixed trace depth or fixed ideal power
  inferred from finite data; rational Groebner bases.
CHECKER: check_r7_bc_squarefree.py; standalone SymPy, exact arithmetic,
  no Groebner computation, no external CAS. Uniform statements have proofs
  below; finite checker cases are regressions, not their proofs.
DELIVERY: committed through the GitHub connector on the dedicated worker branch.
  main and max are not modified.
```

## 0. Sources and controller facts

Files below are relative to `research/general-pq-carry-20260911/`:

- [R] `r3-resj-uniform-astra-20260914.md`, Lemmas 1–2; review
  `controller-uniform/reviews/r3-resj-uniform-astra-b-opus.md`.
- [D] `r5-artin-different-astra-20260914.md`; review
  `controller-uniform/reviews/r5-artin-different-astra-opus.md`.
- [B6] `r6-bc-nonzero-gpt-6-astra-pro-20260915.md`; review
  `controller-uniform/reviews/r6-bc-nonzero-astra-opus.md`.
- [A] `r3-resj-uniform-gpt-6-astra-pro-A-20260914.md`; review
  `controller-uniform/reviews/r3-resj-uniform-astra-A-opus.md`.

Read through the connector on main. The R7 brief supplies the baseline
`c86786a`; this is a supplied baseline, not a locally checked-out commit.
The B6 review's first gap is exactly the low-multiplicity/many-point
sector. The A review retains support gcd 1 and 2 and the stated semigroup
conditions. Neither review supplies a squarefree exclusion.

The R7 T1 facts are retained as controller inputs: the computed primary
ideals and socle weights, the exact d=7 failure of b^3 membership, and
unbounded required exponents. Nothing here claims a fixed-power certificate
or changes those data. The exact C_d ideal is not identified with another
presentation off its zero locus. T2's announced file
`t9-resj-variable-powers-20260915.md` returned 404 when checked; no contents
of that pending file are asserted or guessed. T3's d=48 control remains a
warning: local contact, budgets and polynomial A do not replace the full
residual. The controls below make a related warning explicit for squarefree
trace tests. The failed H10 two-family promotion is not used.

## 1. Setup and a simple-root slope budget

Work over C. Let q be monic of degree d >= 3 and A have degree 2d, with

    q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, [y^2]A=c.

Set

    L = 3q^2-3mq+2by,
    V = 3q^4/8-3mq^3/4+3byq^2/2+mc y^2q+2bc y^3,
    M = 4yA'-6A+L,                    E = V-AM.             (1)

The independent square-form definition is

    B0 = mq/4-by/6,
    E = 6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2
        +mc y^2q+2bc y^3.                                 (2)

The source jets imply y^4 | E. Write lambda = lc(A). The leading row is

    F_d(lambda)=(6-8d)lambda^2-3lambda+3/8=0.               (3)

Both roots are retained. Equation (3) gives deg(E) <= 4d-1; without it
one still has deg(E) <= 4d.

Assume b*c != 0 and put D=A if m != 0, D=A/y if m=0. Then D(0) != 0,
and N=deg(D) is 2d or 2d-1 respectively.

### Lemma 1 — slopes at all but four / two simple roots suffice

Assume D is squarefree and D | V. Let C be the monic product of r distinct
roots of D at which the genuine slope equation

    V'(alpha) = A'(alpha)(4alpha A'(alpha)+L(alpha))        (4)

holds. On the leading locus (3), E=0 follows already if

    m != 0:  r >= N-4;         m = 0:  r >= N-2.           (5)

Without (3), the sufficient thresholds are N-3 and N-1 respectively.
No high-row matching is assumed in this lemma.

Proof. D | E follows from (1). At a root of D the right side of (4)
equals A'(alpha)M(alpha), so (4) is exactly E'(alpha)=0. Since D is
squarefree, D*C | E. Since D(0) != 0 and y^4 | E,

    y^4 D C | E.                                         (6)

Its degree is 4+N+r. With (3), the thresholds in (5) make this degree
at least 4d, greater than deg(E). Without (3), the stated thresholds
make it at least 4d+1. Hence E=0. This includes both m strata without
using a Galois-conjugacy shortcut. QED.

This is a verification bound, NOT an exclusion: it does not prove that
these slope equations hold or are inconsistent. The abstract degree
bound is sharp: lowering either threshold by one permits a nonzero
polynomial y^4 D C of degree 4d-1. Such an abstract residual is not being
asserted to arise from the normalized GGV equation.

### Lemma 2 — the derivative cofactor must be retained

Use the R3 polynomials

    G(t)=2m-4bt-(8mc/3)t^2-(16bc/3)t^3,
    f(t)=tG(t),                 H(t)=q(f(t))-G(t).

If a=a_* is squarefree, H=a K and D(f)=a J, then in C[t]/(a)

    H' = a' K = q'(f) f'-G',
    D'(f) f' = a' J.                                     (7)

In particular H' is not generally zero. No division by f' is made,
so simple roots at which f'=0 are not silently removed.

The slope numerator is

    S(t)=3G^2 H'-8A'(f)(4fA'(f)+3G^2-3mG+2bf).           (8)

The derivative calculation in the ambient polynomial ring gives

    S = 8 E'(f) mod a.                                   (9)

Indeed, with a temporary independent value Q=q(y), differentiate V
as V_y+V_Q q'(y), then substitute y=f(t), Q=G(t). The result is
(3/8)G^2(q'(f)f'-G'). This proves (9) from (1). Consequently the full
set of trace conditions

    Tr(t^k S)=0,   0 <= k < N,                            (10)

is equivalent to S=0 mod a, because the trace pairing is nondegenerate.
A single trace is not equivalent. In C[t]/(t^2-1), t is nonzero and
Tr(t)=0 although the trace pairing is nondegenerate. Likewise
H=(t^2-1)(t+2) is zero modulo a, but H'=2+4t modulo a, not zero.
QED.

The trace nondegeneracy is used only in (10), not as a positivity
statement. It cannot turn an arbitrary nonzero S into Tr(S) != 0.

## 2. The natural scalar trace is already the leading equation

This result concerns the open sublocus on which the *whole* polynomial P
below is squarefree; squarefree D alone does not imply that hypothesis.
The nonsquarefree-P stratum is not discarded from the terminal problem.

Use the following notation:

    m != 0: P=V,       U=A,    W=M,        n=4d,   N=2d;
    m = 0:  P=V/y^3,   U=A/y,  W=M/y^2,   n=4d-3, N=2d-1. (11)

The divisions in the second line are polynomial by the source jets.
In both cases deg(P)=n, deg(U)=N, deg(W)=n-N, lc(P)=3/8 and

    lc(U)lc(W)=lambda((8d-6)lambda+3)=3/8                (12)

on (3). If P is squarefree, define the following elements of C[y]/(P):

    Pi=U'W/P',   Xi=UW'/P',   delta=1-Pi-Xi.              (13)

### Theorem 3 — an automatic, not obstructive, trace

On (3), regardless of whether E=0 or D|V,

    Tr(Pi)=N,       Tr(Xi)=n-N,       Tr(delta)=0.         (14)

If P=UW and P is squarefree, Pi is the indicator idempotent of the roots
of U, but its scalar trace in (14) also holds far away from factorization.

Proof. For a squarefree polynomial P of degree n and leading coefficient
p_n, Lagrange interpolation gives

    sum_{P(alpha)=0} R(alpha)/P'(alpha)
       = [y^(n-1)]R / p_n,        deg(R) <= n-1.          (15)

Apply this to U'W and UW', each of degree n-1. Their leading coefficients
are N*lc(U)lc(W) and (n-N)*lc(U)lc(W). Use (12).
If P=UW, at a root of U, P'=U'W; at a root of W, U'W=0. This proves
the idempotent assertion but is not needed for (14). QED.

Thus deriving this scalar trace from the derivative identity and then
claiming it contradicts the number of simple roots would be circular:
it gives back precisely the leading quadratic, at both roots.

## 3. An all-degree squarefree control with arbitrarily long zero trace prefix

The next theorem is a genuine obstruction to a particular proof mechanism,
not just another presentation of the equations. It gives explicit normalized
non-solutions at every degree, with both leading roots, squarefree D and
squarefree P, for which a growing initial segment of derivative traces
vanishes identically.

### Theorem 4 — first nonzero derivative trace occurs at k=2d-2

For every integer d >= 3 and either root lambda of (3), set

    m=0, b=c=1, q=y^d, A=lambda y^(2d)+y^2+y,
    N=2d-1,
    U=A/y=lambda y^N+y+1,
    P=V/y^3=3y^(2N-1)/8+3y^(N-1)/2+2,
    W=M/y^2,             e=P-UW=E/y^3.                  (16)

These q,A satisfy all prescribed source jets and the degree/leading
conditions. Both U and P are squarefree, U(0)=1, and gcd(U,q)=1. Nevertheless

    E=-K_d y^(2d+2)-J_d y^(2d+1)-2y^4 != 0,             (17)
    K_d=(8d-4)lambda+3,
    J_d=(8d-6)lambda+3/2.

Define delta as in (13) in the etale algebra C[y]/(P). Then

    Tr(y^k delta)=0                  for 0 <= k <= 2d-3,
    Tr(y^(2d-2) delta)=-(8/3)(2d-1)K_d != 0.             (18)

In particular no fixed-length prefix of THESE monomial-weighted derivative
traces can exclude the squarefree sector. This statement does not rule out
other trace expressions, degree-adapted weights, or a different global proof.

Proof of the source and residual assertions. Formula (16) gives the jets
directly. Expanding the independent square equation (2) gives

    E=F_d(lambda)y^(4d)-K_d y^(2d+2)-J_d y^(2d+1)-2y^4.

Use (3). The y^4 coefficient is -2 at every d >= 3, so these are non-solutions,
not counterexamples to B16. No uncomputed high row is being declared zero.

Proof that U is squarefree, at both leading roots. A multiple root beta
would obey

    lambda N beta^(N-1)=-1,
    beta=-N/(N-1),
    lambda=-(N-1)^(N-1)/N^N.                            (19)

The last quantity is negative with absolute value less than 1/N. Put
r=sqrt(d/3) >= 1. The two leading roots are

    lambda_- = 1/[4(1-2r)] < 0,
    lambda_+ = 1/[4(1+2r)] > 0.

Moreover N > 4(2r-1), because 2d+3 > 8sqrt(d/3); squaring reduces this
to 12d^2-28d+27 > 0, whose discriminant is -512. Thus
|lambda_-| > 1/N. Neither leading root can equal (19). U is squarefree.
This proof includes the rational-root degrees d=3r^2; conjugacy is not used.

Proof that P is squarefree. P(0)=2, so a multiple root beta is nonzero.
The equations P(beta)=P'(beta)=0 would give

    beta^N = -4(N-1)/(2N-1),
    beta^(N-1) = -4(2N-1)/(3N).

Their quotient makes beta=3N(N-1)/(2N-1)^2 a positive real number.
This contradicts the first equation. This is an argument about arbitrary
complex beta, not an assumption that the roots of P are real.

Proof of the trace assertions. Differentiating P=UW+e in the polynomial
ring gives

    delta=e'/P' in C[y]/(P).

Here n=deg(P)=4d-3, deg(e')=2d-2, and
lc(e')=-(2d-1)K_d. Therefore (15) makes the trace zero until
k+(2d-2)=n-1, namely k=2d-2. At that first index, (15) gives (18).
Finally K_d cannot vanish at a leading root: direct substitution gives

    F_d(-3/(8d-4)) = 3(d^2