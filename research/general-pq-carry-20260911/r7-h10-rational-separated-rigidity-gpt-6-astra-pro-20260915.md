# H10: complete rational rigidity for a separated first component

**AUTHOR PROOF; independent review pending. Terminal H10 OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Base main `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Requested branch `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.
This is a new, completely decided rational-coefficient class. It is NOT
claimed to be a normal form for the original H10 pair or new to the literature.

## Working packet

TERMINAL CLAIM: decide the full marked A/B systems, not just their germs.
FIRST SUBCLAIM: replace the particular formal inverse construction by
an EXHAUSTIVE result for F=X^m+h(s), with the entire G in C(s)[X].
ESTABLISHED HERE: coefficient descent to C[h], affine rigidity of h,
and the complete kernel polynomial P(F). All constants/zero strata stay.
FIRST GAP: no proof normalizes an arbitrary full H10 F to this form
by a transformation preserving polynomiality of G in X and the source.
FALSIFIER: a non-affine rational h with a polynomial-in-X rational-
coefficient mate of nonzero constant Jacobian.
FORBIDDEN: assume G has the earlier binomial form; assume h polynomial;
drop kernel constants; confuse the H5 degree index m with X-degree m;
apply the result to a mate rational rather than polynomial in X.
CHECK: `check_r7_h10_rational_separated_rigidity.py`; coefficient rows
from direct differentiation, exact finite linear systems, sharp controls.

## 1. Coefficient descent uses the complete G, with no ansatz

Let m>=2, h(s) in C(s), and

    F=X^m+h(s), G=sum_(j=0)^N g_j(s) X^j in C(s)[X],
    J_(X,s)(F,G)=kappa in C*.                           (1)

There is NO degree bound on the rational functions g_j, no restriction
on their poles, and no generic assumption on any g_j. Take missing
coefficients g_j with j>N to be zero.

**Lemma 1.** The function h is nonconstant. Every coefficient g_j is a
polynomial in h, with the exact upper bound

    g_j in C[h], deg_h(g_j)<=floor((N-j)/m).            (2)

The zero polynomial is included; no coefficient is divided by.

*Proof.* If h were constant, the Jacobian m X^(m-1)G_s would be
divisible by X, contrary to (1). In characteristic zero h' is therefore
not the zero rational function. Direct coefficient comparison of

    m X^(m-1)G_s-h' G_X=kappa

gives, for EVERY k>=0, in the coefficient of X^(k+m-1)>0,

    m g_k'=(k+m)h' g_(k+m).                            (3)

Descending induction in k starts with g_k'=0 in the highest m slots,
so those g_k are complex constants. If g_(k+m)=Q(h) is already a
polynomial, (3) integrates to a polynomial in h plus a complex constant.
Indeed the difference has zero derivative in C(s), whose constant field
is C. This also gives the bound (2) by induction. Every integration
constant is retained. QED.

This lemma is valid with any source depending on s alone: its rows
have strictly positive X-degree and therefore do not involve that source.
In particular it has not assumed the sparse model from the previous note.

## 2. All rational separated pairs are triangular

**Theorem 1 (complete classification).** Under (1) there are constants
a,b in C, a!=0, and a polynomial P in C[Y] such that

    h(s)=a*s+b,
    G=-(kappa/a)*X+P(F).                               (4)

Conversely every pair in (4) has exactly the Jacobian in (1).
Thus deg_X G is either 1 or a positive multiple of m. In particular
there is no pair (1) with coprime degrees 1<m<N.

*Proof.* By Lemma 1 write G=Gtilde(X,h), where Gtilde belongs to C[X,h].
A nonconstant rational h(s) is transcendental over C, so substitution
C[X,h] -> C(s)[X] is injective. The Jacobian equation becomes

    h'(s) [m X^(m-1) Gtilde_h-Gtilde_X](X,h(s))=kappa.

Every positive X coefficient in the bracket must vanish. Consequently
there is a nonzero polynomial r(h) with

    m X^(m-1) Gtilde_h-Gtilde_X=r(h),
    h'(s)r(h(s))=kappa.                               (5)

Let Psi be any polynomial antiderivative of r. Then

    Psi(h(s))=kappa*s+eta                             (6)

for a COMPLETELY unrestricted complex integration constant eta.
If h had a pole at a finite s0, the highest term of the nonconstant
polynomial Psi would give a pole on the left of (6), impossible on the
right. Hence h is a polynomial. Degrees in (6) now give

    deg(Psi)*deg(h)=1.

Both degrees are positive. Thus h=a*s+b and r=kappa/a is constant.
Finally use the polynomial coordinates X,F=X^m+h on C[X,h]. The
derivation m X^(m-1)partial_h-partial_X kills F and sends X to -1,
so (5) integrates in these coordinates to (4), retaining every coefficient
of the arbitrary kernel polynomial P. Direct differentiation proves
the converse and the stated X-degree alternative. QED.

The argument treats rational h, all rational g_j, arbitrary integration
constants, missing coefficients, and degree drops. It does not require
an exact Groebner unit-ideal certificate or a generic leading coefficient.

## 3. Uniform decisions at the requested ratios, at this precise scope

The rational separated compatibility problem (1), with deg_X F=m and
deg_X G=n, is EMPTY on EVERY family

    A: n=4m-1, m>=2;
    B: 2n=5m-1, odd m>=3;
    C: n=3m-1, m>=2.                                  (7)

Each n is greater than one and not a multiple of m, so Theorem 1 decides
them uniformly. It decides (2,5),(2,7),(3,7) in this separated model,
not the full marked H10 systems. No high or negative row of the rational
polynomial-in-X problem is omitted: (3) uses every coefficient of G,
and (5) retains the source row.

For a MONIC quadratic first component this class is exhaustive after
an explicit rational shear. If

    F=X^2+b(s)X+c(s), G in C(s)[X], J(F,G)=kappa!=0,

put Y=X+b(s)/2. The change (X,s)->(Y,s) has determinant one and
preserves polynomiality in the first variable. Theorem 1 applied to
F=Y^2+[c-b^2/4] proves

    c(s)-b(s)^2/4=a*s+d, a!=0,
    G=-(kappa/a)[X+b(s)/2]+P(F).                       (8)

This is all-stratum quadratic rigidity over C(s), including poles in
b,c,G and arbitrary zero coefficients. Division by two is a scalar
operation, not a generic-coefficient pivot.

An H5 index m=2 does NOT mean that its complete F is quadratic in z:
its actual z upper degree is 12. No such degree collapse is proved here.
Therefore (8) cannot be invoked as an unconditional decision of (2,7).

## 4. The entire finite Laurent block, including its exceptional zero stratum

**Theorem 2 (complete finite-Laurent classification).** Replace the
hypothesis G in C(s)[X] in (1) by G in C(s)[X,X^-1], with arbitrary
finite negative support. Exactly two possibilities occur:

    h nonconstant: h=a*s+b, G=-(kappa/a)*X+P(F), a!=0;
    h constant:   G=(kappa/m)*s*X^(1-m)+P(X),
                  P in C[X,X^-1] arbitrary.             (9)

In the first line P belongs to C[Y], as in Theorem 1. No lower coefficient
or kernel constant is omitted. Conversely both displayed classes have
Jacobian kappa.

*Proof.* First suppose h is nonconstant, so h'!=0. If the least exponent
j of G were negative, then -h'G_X would have a nonzero coefficient
-h'*j*g_j at X^(j-1). The other term m*X^(m-1)*G_s has least exponent
at least j+m-1>j-1, or vanishes. Thus the coefficient of X^(j-1) in
J(F,G) could not be zero. This contradicts a constant source, since
j-1<0. Therefore the ENTIRE negative block vanishes, and Theorem 1
applies to the resulting polynomial-in-X G, not just a selected prefix.

If h is constant, the full equation is m*X^(m-1)*G_s=kappa, so direct
integration in C(X)(s) yields the second line. The integration constant
lies in C(X); because the original G and the particular term are finite
Laurent polynomials in X over C(s), their difference belongs to
C[X,X^-1]. One can also obtain this by integrating each Laurent
coefficient separately, which keeps every zero stratum. This proves
both necessity and sufficiency. QED.

In particular the nonconstant-h sector is EMPTY for every A/B/C
coprime upper-degree pair in (7), even when the entire finite Laurent
negative block is allowed initially. However the FULL Laurent problem
without that sector restriction is NONEMPTY. For any m>=2 and n>m,

    F=X^m, G=X^n+(kappa/m)*s*X^(1-m)

is an exact supported Laurent solution. It has no required H10 outer
faces and is not a descended H10 solution. This control prevents
promoting the first line of (9) after deleting the h=constant stratum.

## 5. Why the formal examples and rational controls are consistent

The formal-source note in this delivery constructs, for n=dm+1,

    F=X^m+h(s),
    G=sum_(k=0)^d binom(n/m,k) h^k X^(n-mk)+X,
    h+[binom(n/m,d)/(d+1)]h^(d+1)=s.

These have J=-1 but h is algebraic NONRATIONAL, so Theorem 1 does not
apply. Its proof identifies precisely their missing termination: the
polynomial antiderivative Psi has degree d+1>1 in (6). No choice of
integration constant can make its inverse rational.

More generally replace the added X by lambda X with ANY lambda in C,
and append ANY polynomial kernel P(F). The scalar source equation is

    lambda*h+[binom(n/m,d)/(d+1)]h^(d+1)=s+eta.         (10)

The same degree proof excludes every rational h for d>=1, including
lambda=0 and every eta. At a chosen formal value h(0)=h0, regularity
and unit source force lambda+binom(n/m,d)h0^d!=0; a critical value cannot
supply a regular formal branch. Thus no zero stratum of this enlarged
scalar-source family was saturated away merely for convenience.

Finite Laurent support in X is ALSO essential to Theorem 2. An exact rational
countercontrol is

    F=X^2+s^-2, G=X*s/(2*F), J_(X,s)(F,G)=1.           (11)

The mate has a genuine denominator F in X and is not in C(s)[X].
Direct differentiation verifies (11). Extending either theorem to arbitrary
rational mates would therefore be false. No theorem of this note makes
that extension or asserts that a rational inverse is polynomial descent.

## First gap

The full same-coefficient H10 system has not been reduced to (1) or (8).
Its mixed z coefficients, negative block and both endpoint marks have
not disappeared. Theorem 1 finishes the rational separated problem;
Theorem 2 of the formal-source note finishes termination in the explicit
algebraic control. Neither provides the missing global normalization.
Full (2,7),(3,7), uniform A/B emptiness and unrestricted JC2 remain OPEN.

## Controls and verification

Predictions P5--P6 in WORKING_PACKET.md were fixed before the checks. The
coefficient oracle rebuilds (3) directly from arbitrary functions g_j(s).
Exact finite linear systems keep every coefficient allowed by the PROVED
bound (2) and retain their nullspaces; they agree with (4) for affine h
and are inconsistent for the tested nonlinear rational h. They are
regressions for the universal proof, not its replacement.
The countercontrol (11), affine/sheared mates, arbitrary polynomial
kernels, the Abhyankar variable-source pair, and Jacobian-zero controls
are checked independently by differentiation. The dedicated legacy
near-Keller/finite-row/endpoint scripts were not replayed; no claim uses
their incomplete prefixes or promotes them to this separated form.
The finite-Laurent oracle also differentiates arbitrary negative blocks
and the complete h=constant controls, retaining their source and kernels.
No independent review, literature novelty claim or repository-wide gate.

Validation: 127 exact checks, with ten explicit characteristic-zero
linear Nullstellensatz identities stored in the JSON report. The two
monic coprime-degree certificates concern the separated systems only;
kappa remains a variable in those certificates. No fixed full H10
system is called a unit ideal.

Publication reconciliation: main remains 4a7add6. The requested branch
advanced to e0cbd81d15aeaf16803b8d381aac87ed5b49eeac during this work.
Its new nonseparated rational monomialization note was read; it does
not decide the full A/B systems and is not used as a hypothesis here.
No existing file on that branch is changed by this delivery.
