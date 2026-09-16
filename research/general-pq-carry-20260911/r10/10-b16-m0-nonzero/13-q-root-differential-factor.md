# R10-10: exact q-root differential divisor and its quartic pullback

Decision: FOLLOW THROUGH, then PIVOT from a second-factor-allocation claim.
Status: AUTHOR PROOF of the polynomial identities below.  They retain every
q-root multiplicity and coefficient-zero stratum; they do not close the
source fibre.

Keep the complete actual-source scalar equation `E=0`, with

    m=q(0)!=0,  b=xi^2!=0,  c=-3b.

Define

    N=2y A A' - 3A^2 + b y A + 3b^2 y^3,                 (1)

and

    Jq=q^3-2m q^2+4by q-8A q+8m A-8mb y^2.              (2)

## 1. Exact off-shell identity

Direct expansion of the ORIGINAL square gives the polynomial identity

    8E + 16N - 3q Jq = 0.                                (3)

Therefore every complete source solution satisfies

    N=(3/16)q Jq.                                        (4)

No division, root classification, or residual truncation enters (3).

The leading term of `Jq` is

    (1-8lambda)y^(3d).                                   (5)

It is nonzero on both retained leading branches: `lambda=1/8` does not
satisfy `(64d-48)lambda^2+24lambda-3=0` for integer `d>=1`.
Consequently

    deg Jq=3d.                                            (6)

Thus the new factor is not secretly a bounded-degree accessory polynomial.

## 2. The q-root Riccati congruence, including repeated q-roots

The already proved `gcd(A,q)=1`, together with `q(0)=m!=0`, means that both
`A` and `y` are units in the finite algebra

    T_q=S[y]/(q).

Put

    X=A/(b y) in T_q.                                     (7)

Reducing (4) modulo `q` gives `N=0`, which after substituting `A=byX`
is exactly

    2y X X' - X^2 + X + 3y = 0             in T_q.       (8)

Equation (8) is an algebra congruence; it includes all infinitesimal jets at
multiple q-roots.  No use is made of a pointwise division by `q'`.

This verifies Prediction 2 of note 12.

## 3. Exact A-side unit relation

Reducing (4) modulo `A` gives

    q Jq = 16 b^2 y^3                    in S[y]/(A).     (9)

Thus both `q` and `Jq` are units on the selected A-factor.  Taking norms in
the free rank-`2d` algebra `S[y]/(A/lambda)` gives

    Nm_A(q) Nm_A(Jq)
      = (16b^2)^(2d) Nm_A(y)^3,                           (10)

with

    Nm_A(y)=-m^2/(4lambda).                               (11)

No genericity enters (10).

## 4. Pullback to the quartic selected factor: the new norm is not independent

Use the selected quartic algebra of notes 05--09:

    y=P(z)=zC(z),
    q=2xi C(z),
    A=0,
    m=u xi.

Substitution into the literal polynomial (2) gives the unexpectedly sharp
identity

    Jq(P(z)) = 8 xi^3 z^3 C(z)^2          in S[z]/(H).    (12)

Equivalently, because `P=zC`,

    Jq(P)=8xi^3 z P^2.                                    (13)

Every factor on the right is a unit in `S[z]/(H)`. Multiplying (12) by
`q=2xi C` recovers (9) identically:

    (2xi C)(8xi^3 z^3 C^2)
       =16xi^4(zC)^3
       =16b^2P^3.                                         (14)

Thus the q-root divisor does **not** create a second independent factor
allocation on the selected quartic cover.  Its norm relation (10) is the
norm of the already explicit source coordinate `z=2xi y/q`.

This is a useful negative result: any proof that treats `Nm_A(Jq)` as an
independent source norm double-counts the same quartic coordinate.

## 5. What survives

The Riccati congruence (8) lives on the different rank-`d` algebra `T_q` and
is not erased by (12).  It is the only genuinely new information from this
route.  A successful continuation must exploit (8) as a trace/residue or
finite-algebra differential constraint **before** transporting it to the
A-factor, where it collapses to (12).

Prediction audit of note 12:

1. PASS: exact divisibility (3)--(4).
2. PASS: scheme-theoretic Riccati congruence (8).
3. PASS: source unit relation (9)--(11).
4. FAILS AS A SECOND ALLOCATION: the quartic pullback is the explicit
   monomial (12), so its A-side norm is not independent.
5. PASS: `deg Jq=3d`; no hidden bounded-degree factor occurs.

PERSISTENCE DECISION: PIVOT to a residue/trace consequence of (8), or to
the fixed-source support-gcd split.  Do not spend another round taking
norms of (9).
