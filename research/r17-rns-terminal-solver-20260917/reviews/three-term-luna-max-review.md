# Independent Luna Max review: three-lower-term exclusion

Review date: 20 September 2026.
Frozen base: c9091447fbb65ddc26ce751feb2bc7b1b93ef32d.
This is an independent packet review only; it does not promote the note,
PLAN, or the proof graph.

## Frozen inputs

    55e511d911a7d58b0db3987ab0c10eeae262e69b9483c30775ddf9e0d635b811  research/r17-rns-terminal-solver-20260917/05-three-lower-term-theorem.md
    3a0b8cd293847ff410372772b6a77a736b4279273ac569d4a31cd205b3877ec1  research/r17-rns-terminal-solver-20260917/scripts/check_three_term.py
    e54d6bdadf21b9b855295d02e1d8a7e9d789f621688ebdc2bb2619537b7486d2  research/r17-rns-terminal-solver-20260917/results/three-term-checks.json
    b01cae933309a244014dd7b832c5e4ed0641bb7c1ea6d209d41b9fb52b45e8c1  research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/continuation/02-arbitrary-mixed-subring-classification.md
    9a05af19c793f7a96f27d3f40e65f97b0f8a35decca1fa43bfb613f400423318  research/r17-rns-terminal-solver-20260917/13-u2-terminal-composition.md

## Replay

Command:

    PYTHONDONTWRITEBYTECODE=1 python3 research/r17-rns-terminal-solver-20260917/scripts/check_three_term.py

Result:

    status=PASS
    terminal_verdict=OPEN
    assertions_total=8961
    eliminant_strata={
      D_zero_retained:112,
      h_positive:838,
      h_negative:665,
      repeated_factor_exception:15,
      h_zero:70
    }

The checker reports the frozen note, checker, and U2 hashes above. It is an
exact calibration of the written theorem, not an unbounded emptiness proof.

## Proof audit

For D=aj-bi nonzero, the native gradient equations on the torus solve for

\[
X=x^{a-1}y^b=(id\,t-j)/D,\qquad
Y=x^{i-1}y^j=(b-ad\,t)/(cD),\qquad t=y^d/x.
\]

The rectangle gives 1 <= M < N for N=d(a-1)+b and M=d(i-1)+j. After
reducing by g=gcd(N,M), the equations have a torus solution exactly when
A(t)^m=B(t)^n, with (n,m)=(N/g,M/g). The Bezout lift in the note is
literal: if en+fm=1, Z=A^e B^f satisfies Z^n=A and Z^m=B; a g-th root
of Z then gives actual x,y. No unreduced root-of-unity component is used.

The Laurent eliminant has the correct form

\[
C\,t^h(id\,t-j)^m-(b-ad\,t)^n,\qquad
h=(a-1)m-(i-1)n.
\]

The forbidden values 0, t1=j/(id), t2=b/(ad) are handled explicitly: at
t1 only the second summand is nonzero, and at t2 only the first is nonzero.
For h<0, clearing the negative power gives a nonzero constant and degree
n-h>m. For h=0, a possible root at zero is simple, since bm=jn and

\[
F'(0)=ndb^{\,n-1}(a-i)\ne0
\]

with i=a excluded by the removed top corner. For h>0, the constant term is
-b^n; unequal degrees force nonconstancy, while equal degrees can be
constant only if h=m=1,n=2. Coefficient comparison then gives i=a/2,
j=(b+d)/2, d=j=b, C=2ab, and c^2=4, exactly the repeated-factor
exception. Thus every other eliminant has an admissible root and hence an
affine critical point.

The D=0 branch is not divided out. The identity

\[
bxP_x-ayP_y=bx-ad\,y^d
\]

and x=(ad/b)y^d reduce P_x to a polynomial with constant term one and
nonzero top coefficient, so it has a nonzero root; the identity then forces
P_y=0. This covers c=0 as well.

The repeated exception is genuinely noncritical, not a missed eliminant root:

\[
P=x+y^b(x^{a/2}\mathbin{\pm}1)^2.
\]

At a root of x^(a/2) plus or minus 1, P is constant on the vertical source
line and all positive-y coefficient polynomials have a common root. The
literal U2 source-line lemma in continuation section 2 applies. Its weighted
proof is valid: after translating the line, the Jacobian restriction forces
positive coefficient orders at least two and Q(0,y)=lambda*y+mu; the least
weighted parts give

\[
J(F_0(x^p y^q),H)
=-\ell x^{p-1}y^{q-1}F_0'(x^p y^q)H,
\]

with ell <= -p, nonzero and of strictly negative weight. Higher weighted
parts cannot cancel it. This is a literal source-line input, not the broader
U2/BP theorem for arbitrary RNS components.

The zero and axis strata are complete. For P=x+G(y)+x^a y^b, the polynomial

\[
y^{a+b-1}G'(y)^{a-1}+b^{a-1}/a^a
\]

is nonconstant with nonzero constant; its roots have yG'(y) nonzero, and
x=(a/b)yG'(y) makes both derivatives vanish. Extra pure-x terms are handled
on y=0 when d>=2, and by exchange when d=1. Vanishing linear coefficients
either leave a critical origin or the exchanged fixed-P case. Nonzero linear
coefficients are normalized by invertible scalar source and target maps; the
displayed choice of rho,tau,sigma makes all three coefficients exactly one
and preserves mate existence.

## Verdict and scope

**INDEPENDENT-PASS-WITH-SCOPE.** The written theorem is correct for a
nonzero northeast monomial x^a y^b, a,b>=2, and at most three nonconstant
lower monomials in the closed rectangle, with unrestricted polynomial mate
degree. The checker independently confirms the algebraic strata and
mutation controls.

The first unsupported bridge is outside this theorem:

    arbitrary full-support RNS component
      -> a component with at most three lower monomials
      or with the literal U2 common-root/source-line hypothesis.

The current RNS/U2 interface note correctly records that rectangular support
alone does not supply that bridge. Four-or-more lower supports, arbitrary RNS
emptiness, and JC2 closure remain open. No universal RNS or JC2 conclusion is
claimed here.
