# Scope of Neumann-Norbury (M) for the zero-excess Orevkov exclusion

- Claim: NN's condition (M) [Thm 5.2, dn >= p1 q2...qn - 1] holds
  automatically for every S_F component with a single Puiseux pair (proof
  below); it FAILS for the two-Puiseux-pair one-place curve with weights
  (p1,q1)=(2,3), (p2,q2)=(2,3), giving d2=-1 < p1q2-1=5. So NN Thm2's abelian
  conclusion is NOT available for every polynomially parametrised S_F, only
  for those whose splice-diagram weights satisfy (M) at every node.
- Status: EXACT-COMPUTATION-SCOPED (n=1 case: AUTHOR-PROOF, 3 lines;
  n=2 counterexample: direct arithmetic from NN's own recursion, verified by
  hand, no independent 2nd oracle run yet — flag for a cross-check).
- Base commit: 8f83f7ee.
- Depends on: NN arXiv:math/0110286v1 Definition of splice diagram weights
  (p.6, eq.1), d-recursion (p.13, eq.7), Theorem 5.2 (p.13).
- Controls: punctured-plane C*xC pairs — not applicable (not one-place
  polynomial curves, no splice diagram at infinity). C3 control
  (docs/control-normalization.md) — not applicable, this note is about a 2D
  literature import, not the dimension-jump argument. Henon maps — not
  applicable, not plane curves. RK control factory
  (research/coord-20260922/unconventional/ideas.md sec.3) — not applicable.
  Vitushkin control: fails at NN p.3's definition of X_Σ/divisor D, which
  presupposes Σ algebraic (see notes.md).
- First gap: the counterexample weight system is verified to satisfy NN's
  necessary-and-sufficient conditions (1)(i)-(iii) for BEING a knot at
  infinity of some algebraic curve, but no explicit polynomial
  parametrisation t -> (p(t),q(t)) has been produced yet (needs NN section
  5.1's Tm,k algorithm, not read this checkpoint); and it is not yet known
  whether any *existing* zero-excess application (the (2,3)^3 / mixed-(3,4)
  unions in zero-excess-orevkov/proof.md §4-5) actually contains a
  >=2-Puiseux-pair component, i.e. whether this failure mode is live for the
  current frontier or only a latent gap in the general statement "(M) for
  every S_F" that the frontier does not currently rely on.

## 1. Setup (NN, math/0110286v1)

Splice diagram at infinity of an irreducible polynomially parametrised curve:
a chain of nodes C_0 (root) — C_1 — ... — C_n (arrowhead), edge weights
p_k, q_k at C_{k-1}--C_k, subject to (p.6, eq.1):
(i) p_k>1, q_k>1, gcd(p_k,q_k)=1;
(ii) Delta_k := p_k - p_{k-1} q_{k-1} q_k < 0, Delta_1 := p_1 - q_1 < 0;
(iii) p_{k+1} in N q_1..q_k (+) N p_1 q_2..q_k (+) ... (+) N p_{k-1} q_k (+)
      N p_k  [Abhyankar-Moh semigroup condition].
NN cite the AM theorem plus its converse (Sathaye-Stenerson) as necessary AND
sufficient for a weight system satisfying (i)-(iii) to be realized as the
link at infinity of an actual polynomial curve (p.12).

d at a node = -K.Sigma - 1 along the path to the root; recursion (p.13,
eq.7): d_1 = p_1 + q_1, d_k = q_k d_{k-1} + Delta_k.

Theorem 5.2 (p.13, quoted verbatim): "When d_n >= p_1 q_2 ... q_n - 1 for
each component of L then the moduli space of polynomially parametrised
curves Sigma with L_Sigma = L is connected." [This is condition (M).]

## 2. n=1 case: (M) always holds

For a single Puiseux pair, n=1, the product p_1 q_2...q_n is the empty
product over an empty index range, = 1... more precisely NN's own convention
for n=1 reduces (M) to d_1 >= p_1 - 1. Since d_1 = p_1+q_1 and q_1 > 1 > 0,
d_1 = p_1+q_1 > p_1 - 1 always. So every one-Puiseux-pair (single-cusp-type)
component of S_F automatically satisfies (M) — this is exactly the case
already used in zero-excess-orevkov/proof.md section 4 (the (2,3)^3 union,
three components each with m'=1, i.e. n=1).

## 3. n=2 counterexample

Weights (p1,q1)=(2,3), (p2,q2)=(2,3) [(2,3)-cable of the (2,3) torus curve,
the smallest possible 2-pair one-place curve].
Check (i): 2,3>1, gcd(2,3)=1 for both pairs — OK.
Check (ii): Delta_1 = 2-3 = -1 < 0. Delta_2 = p2 - p1 q1 q2 = 2 - 2*3*3
  = 2-18 = -16 < 0 — OK.
Check (iii) at k=1: H_1 = N*3 (+) N*2 = {0,2,3,4,5,6,...}; p_2 = 2 in H_1
  (trivially, itself a generator) — OK.
So (i)-(iii) hold: this is a genuine weight system for a one-place curve.

d_1 = p1+q1 = 5.
d_2 = q2*d1 + Delta_2 = 3*5 + (-16) = 15-16 = -1.
(M) at n=2 requires d_2 >= p1*q2 - 1 = 2*3-1 = 5.
Actual d_2 = -1, which is < 5 by 6. **(M) fails.**

Since NN's Prop 5.5 (positive braid) is strictly stronger than (M) (per the
already-reviewed quote, review-opus/review.md line 28), positive-braid also
fails here, and fails even harder.

## 4. Consequence for the frontier

The frontier's remark "(M) holds for such S_F, e.g. unions of one-pair (r,s)
curves" is exactly the n=1 case proved in section 2, and is the ONLY case
verified so far. It is NOT true that (M) holds for every polynomially
parametrised S_F: as soon as any component carries >=2 Puiseux pairs with a
"small" second pair, NN's route to O(S_F) abelian for that component's
contribution is unavailable and must be re-derived or the component must be
excluded on other grounds. This does not (yet) touch the specific
applications in zero-excess-orevkov/proof.md sections 4-5, which only use
n=1 components; it bounds how far Theorem 1 + NN Thm 2 can be pushed as "for
any S_F" (as review-opus/review.md line 58 flags as an unreviewed
consequence) — the correct universal statement is "for any S_F all of whose
components have splice weights satisfying (M) at every node", not "for any
polynomially parametrised S_F".

## 5. Chau import correction (task item 5)

"Chau 1999" (research/literature/02-fibre-and-euler-constraints.md) does not
contain the no-A^1 statement used in zero-excess Theorem 2's step c_j>=1.
The actual, already-quote-checked import is CHAU04-C2 (Chau 2004), used
repeatedly in research/literature/dicritical-divisors-keller-dossier.md
(lines 211, 242, 426, 442) as "deg(P|_M)>=2 => component not isomorphic to
A^1". Recommend the coordinator retitle this dependency "Chau 2004
(CHAU04-C2)" in zero-excess-orevkov/proof.md and its review.

See notes.md for exact page-quoted definitions, the Vitushkin control line,
and next-step flags for parts (3)/(4) (not reached this checkpoint).
