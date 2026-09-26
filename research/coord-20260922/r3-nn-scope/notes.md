# NN scope: does condition (M) hold for every S_F? (round 3, checkpoint)

Base commit 8f83f7ee. Status: EXACT-COMPUTATION-SCOPED for the answer to (2);
QUOTED-CHECKED for (1) and (5); (3)/(4) OPEN (not reached this checkpoint).

## (1) NN definitions and Thm 5.2, quoted from arXiv:math/0110286v1
(fetched to scratchpad via curl, read with `helpy_pdf action=read mode=text`;
not committed — no project file).

- p.6, Fig.1 / eq.(1): splice diagram at infinity is a linear chain of nodes
  C_0 (root, "•") — C_1 — C_2 — ... — C_n (arrowhead = the knot K), edge
  weights p_1,q_1 at C_0–C_1, ..., p_n,q_n at C_{n-1}–C_n. Necessary and
  sufficient conditions on the weights for a plane-curve knot at infinity:
  "i. p_k>1, q_k>1, (p_k,q_k)=1 ii. Δ_k = p_k − p_{k−1}q_{k−1}q_k < 0 and
  Δ_1 = p_1 − q_1 < 0 iii. p_{k+1} ∈ N q_1q_2...q_k ⊕ N p_1q_2...q_k ⊕ ... ⊕
  N p_{k−1}q_k ⊕ N p_k" (p.6). (iii) is "the semi-group condition of
  Abhyankar and Moh" (p.6). NN cite the AM theorem and "its converse by
  Sathaye and Stenerson" as giving necessary+sufficient conditions for the
  moduli space to be non-empty (p.12) — so any weight system obeying (i)-(iii)
  is realized by an actual polynomial curve.
- p.12-13: d at a node = −K·Σ−1 along the path to the root (Fig.2); recursion
  "d_k = q_k d_{k−1} + Δ_k, d_1 = p_1+q_1" (eq.7, p.13).
- p.13, Theorem 5.2 (the exact form of condition (M)): "When d_n ≥
  p_1q_2...q_n − 1 for each component of L then the moduli space of
  polynomially parametrised curves Σ with L_Σ = L is connected."
- p.3, Thm 2 / p.14-16, Prop 5.5, Cor 5.7 (already quoted by the reviewer,
  `zero-excess-orevkov/review-opus/review.md` lines 25-29): Thm 5.2 gives
  O(Σ) abelian (via Thm 1 LCP-invariance + connectedness + Nori/immersion);
  Prop 5.5 gives the strictly stronger positive-braid criterion d_n >
  p_1q_2...q_n; Cor 5.7 connects that stronger class. Reviewer already
  QUOTED-CHECKED these against the PDF.
- p.1 remark: NN attribute to Orevkov [17] the unconditional statement
  "positive braid at infinity ⇒ O(Σ) abelian, for ANY curve" (not just
  polynomially parametrised ones); Thm 5.2/(M) is NN's own, weaker-hypothesis
  route, valid only for polynomially parametrised Σ.

## (2) Does (M) hold for EVERY irreducible one-place curve? — NO

Single Puiseux pair (n=1, cusp-type S_F component, the case already used in
`zero-excess-orevkov/proof.md` section 4): d_1 = p_1+q_1, and (M) reads
d_1 ≥ p_1·(empty product) − 1 = p_1 − 1, i.e. q_1 ≥ −1, always true. So every
one-Puiseux-pair curve trivially satisfies (M) — matches the frontier's
"e.g. unions of one-pair (r,s) curves" remark.

n=2 (two Puiseux pairs) is where it can fail. Write e_k := d_k − p_1q_2...q_k.
e_1 = q_1. Using (7): e_k = q_k e_{k−1} + Δ_k. Condition (M) at k=n is
e_n ≥ −1.

**Smallest violating weight system**: (p_1,q_1) = (2,3), (p_2,q_2) = (2,3)
[a (2,3)-cable on the (2,3)-torus curve, i.e. the smallest possible
2-Puiseux-pair one-place curve, taking the smallest legal pair twice].
Check (1)(i)-(iii): p_i,q_i>1, coprime — OK. Δ_1 = 2−3 = −1 < 0 — OK.
Δ_2 = p_2 − p_1q_1q_2 = 2 − 2·3·3 = −16 < 0 — OK. (iii) at k=1: H_1 = N·3 ⊕
N·2 = {0,2,3,4,5,...}; p_2 = 2 ∈ H_1 (trivially, the generator itself) — OK.
So this is a genuine weight system for a one-place curve's link at infinity.

Direct arithmetic (eq. 7, hand computation, <1s, no Sage needed):
d_1 = p_1+q_1 = 5. d_2 = q_2 d_1 + Δ_2 = 3·5 + (−16) = −1.
(M) at n=2 requires d_2 ≥ p_1 q_2 − 1 = 2·3 − 1 = 5. Actual d_2 = −1 ≪ 5.
**(M) fails.** (Positive-braid Prop 5.5 fails even more strongly, since it is
strictly stronger than (M).)

So: **(M) does NOT hold for every S_F component with one place at infinity.**
It holds automatically for every single-Puiseux-pair component (the case the
frontier's E=0 applications so far actually use), and can fail as soon as a
component has ≥2 Puiseux pairs with small second-pair weights relative to the
first. The semigroup/AM condition (iii) does not by itself imply (M): (iii)
only bounds p_{k+1} from *membership* in a semigroup, not from below by the
size needed for (M).

Explicit polynomial parametrisation of the (2,3)-cable-of-(2,3) example is
NOT yet produced (needs NN's Tm,k algorithm, section 5.1, not read this
checkpoint) — flagged as next step, not required for the yes/no answer above
since NN's own AM-converse (Sathaye-Stenerson) already guarantees
non-emptiness of the moduli space for any weight system passing (1)(i)-(iii).

## (3)/(4) Unions; Zariski-van Kampen / GAP cross-check — NOT REACHED

Stopped at first checkpoint per instructions. The natural next targets: (a)
does the E=0 application already in `zero-excess-orevkov/proof.md` §4-5 (the
(2,3)^3 and (3,4)/(2,3)-mixed unions) ever need a >1-Puiseux-pair component —
if not, (2)'s failure mode is currently vacuous for existing applications;
(b) find the smallest UNION configuration whose shared-cabling weights force
(M) to fail, then run the braid-monodromy/GAP pipeline from
`research/coord-20260922/r2-l5-edge-sigma/` on it.

## (5) Chau "no-A^1" import — mislabelled in the task prompt, already QC'd

The task names "Chau 1999" for the step c_j≥1 in zero-excess Theorem 2
(`Γ_j ≇ A^1`). `research/literature/02-fibre-and-euler-constraints.md` (Chau
1999, Thms A/C) does NOT contain a no-A^1 statement. The actual import,
already labelled and quote-checked in the repo, is **CHAU04-C2** (Chau 2004,
not 1999): `research/literature/dicritical-divisors-keller-dossier.md` lines
211, 242, 426, 442 use it repeatedly as "deg(P|_M) ≥ 2 ⇒ Γ ≇ A^1"; its source
quote/citation is defined earlier in that same dossier's source table (not
re-opened here — read its first 20 lines to locate the CHAU04 citation block
before trusting the label further). **Action for the coordinator**: correct
"Chau 1999" → "Chau 2004 (CHAU04-C2)" wherever the zero-excess proof or its
review cites this step, to avoid a stale citation propagating.

## Control (Vitushkin)

`zero-excess-orevkov/proof.md`'s own control line already states it: "Vitushkin
data lack the finite normalization and Lemma 5.2" — i.e. NN's Thm 1
(LCP-invariance) and Thm 5.2 (moduli connectedness) are stated for
*algebraic* plane curves compactified in a surface X_Σ with a divisor at
infinity (p.3, "Let X_Σ be a compactification of C^2 on which Σ meets the
divisor at infinity D transversally"); a non-algebraic braided (Vitushkin-
type) configuration with the same link has no such X_Σ/D, so Thm 5.2's
"moduli space of polynomially parametrised curves with link L" is not even
defined for it — the failure line is p.3, the sentence defining X_Σ, D and
the horizontal-curve correspondence, which presupposes Σ algebraic.
