# TR-Keller packet 00 — unit/integral coordinate at a missing prime

20 September 2026. Author derivation only. Independent review required.
Does not prove TR-Keller, JC2, or a counterexample. Does not promote graph nodes.

PARENT: 3, native endgame (Keller trace regularity / nonvanishing)
SOURCE: one hypothetical plane Keller pair, original coordinates
CONSUMER: restrict the missing primes that M1 sends to a lower-trace pole

## TERMINAL CLAIM

Let F=(P,Q) be a polynomial Keller pair, J(P,Q)=κ in C*,
A=C[P,Q] subset B=C[x,y], K=Frac(A), L=C(x,y), N=[L:K]>=2.
Let h subset A be height one, R=A_(h), S' the integral closure of R in L,
and q a missing prime of S' over h (so S'_q does not contain both x and y).

Write a=v_q(x) in Z union {+∞} and c=v_q(y) in Z union {+∞}.
Missing means min(a,c)<0.

**Claim A (proved below).** There is no missing prime with a>=0 and c<0 at
which the q-initial forms of both P and Q are nonvanishing (no leading-term
cancellation). Equivalently: if x is integral at a missing place where y is
polar, then at least one of P,Q is resonant at that place.

**Claim B (not proved).** The resonant mixed-sign places cannot occur for
Keller pairs either; or the LOWER coordinate-trace pole already forced by
M1 at such a missing branch is incompatible with the two Keller derivations
∂_U Tr = Tr ∘ D_U and ∂_V Tr = Tr ∘ D_V.

Claim A is the content of this packet. Claim B is refined in 01. The task is
not to re-prove existence of a trace pole: M1 already supplies one below
degree N at its reviewed scope.

## ESTABLISHED

- Target specification: docs/target.md. Four identities follow from mu=1
  (docs/proof.md, Theorem 2). JC2 remains OPEN.
- Finite normalization A subset B, open immersion of the source plane into
  X=Spec A, purity of the boundary, nonproper locus = pi(Z)
  (docs/proof.md, Theorems 3-5). Scope: author reconstruction of standard facts.
- M1 / review 153, INDEPENDENT-PASS WITH SCOPE: for dominant quasi-finite plane
  maps and N>=2, Tr(x^j), Tr(y^j) in A_(h) for all 1<=j<N iff no missing prime
  lies over h. For Keller, a missing prime is therefore equivalent to a pole
  of some lower coordinate trace. Not TR-Keller.
- Review 139, OPEN / local obstruction: at a smooth target divisor every pure
  pole is locally exact. F_m=(x, x y^m + y) is the mandatory stress test.
- Note 112, EXACT-COMPUTATION-SCOPED: G_N=(x y, y^N) kills lowering the
  detector range without using kappa.

## Trace boundary: Newton identities are weaker than M1

There is an elementary field-theoretic sanity check. Let R be a DVR in K,
let L/K have degree N, let S be the integral closure of R in L, and let q be
a prime of S. If v_q(y)<0, then at least one power sum

    Tr_(L/K)(y^j),  1<=j<=N,

does not lie in R. Indeed, if all N power sums were in R, Newton identities
would put every coefficient of the characteristic polynomial of multiplication
by y in R. Then y would be integral over R, hence lie in S and have
nonnegative valuation at every q, contradiction.

The upper bound N is sharp for this elementary argument. With K=C((pi)) and
alpha^N=pi^(-1), one has

    Tr(alpha^j)=0 for 1<=j<N,
    Tr(alpha^N)=N pi^(-1).

Thus Newton identities alone do NOT force a pole below N. In the actual
quasi-finite plane normalization, reviewed M1 is stronger: a missing branch
already forces a pole in one of the LOWER coordinate traces 1<=j<N.
Accordingly the native endgame is now precisely Keller-specific regularity
or incompatibility of that M1 pole, especially on the resonant mixed-sign
and both-polar classes. Do not spend a new lane merely proving that some
power trace has a pole.

## Proof of Claim A

Let q be missing over h, with a=v_q(x)>=0 and c=v_q(y)<0.
Both P and Q lie in A subset R subset S'_q, so v_q(P)>=0 and v_q(Q)>=0.

Complete at q: choose a uniformizer t of S'_q and units u,w with
x = u t^a, y = w t^c.
The q-weight of a monomial is wt(x^i y^j)=a i + c j.
Write in_q(P) for the sum of those terms of P of minimal weight M_P.
Then v_q(P)>=M_P, with equality iff in_q(P)(u,w)!=0 in the residue field.
The same holds for Q.

Assume both initial forms are nonvanishing. Then M_P=v_q(P)>=0 and
M_Q=v_q(Q)>=0. Every monomial in the support of P satisfies a i + c j >=0.
Since a>=0 and c<0, the case i=0, j>=1 gives c j<0, which is forbidden.
Hence P has no term y^j with j>=1: P(0,y) in C. The same holds for Q.
As global polynomials, P=p0 + x P1, Q=q0 + x Q1.
Differentiating gives J(P,Q) divisible by x. A nonzero constant kappa is
not divisible by x. Contradiction.

Hence at least one of in_q(P), in_q(Q) vanishes at (u,w). That is Claim A.
The same argument with x and y swapped gives the symmetric statement.

## Controls

F_m is resonant in Q on the escaping sheets (v(x y^m)=v(y)) and is not
Keller. Automorphisms have no missing prime. G_N is not quasi-finite.

## FIRST GAP

Resonant mixed-sign places and both-polar places remain. See packet 01 for
the v(x)=0 split. Do not infer TR-Keller.

## EVIDENCE CLASS

AUTHOR-PROOF for Claim A only. OPEN for Claim B and TR-Keller.
NOT INDEPENDENT-PASS.
