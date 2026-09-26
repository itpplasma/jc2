# Review of genus-drop-attack/proof.md

Reviewer: Sonnet worker, fresh, independent, no prior authorship of the
target material. Base revision `300393d44bb9b256b919e84f2ef10f372adfeaf0`
(matches the proof's stated base). Files reviewed: `proof.md`,
`check_genus_drop_budget.sage`.

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.**

The proof's own claimed status for the assigned goal — OPEN, with the
"reduction" actually equivalent to JC2 itself (Corollary D3), not a
proper sub-case — is accurate. I found no error that upgrades this to a
proof or downgrades it to REFUTED/FAIL. The stated first gap (no global
inequality bounding the total drop or the (B)-excess) is real: Theorem E
genuinely exhibits local data satisfying every hypothesis in A-D while
producing a positive drop, and I could not find a hidden contradiction
either.

## What I independently checked

**Computation (EXACT-COMPUTATION-SCOPED, re-oracled).** I wrote
`independent_oracle.py`, using tools disjoint from the author's script
(hand Riemann-Hurwitz + the standard plane-curve identity
`2*delta = mu - r + 1` for the generic/special genus of the
`z^m+w^2+w^3=t` family, instead of Singular `genus()`; sympy root
multiplicities instead of Sage/Singular factorization for the Whitney-cusp
control). All numbers match: generic genus, the two special genus drops
G = gcd(m,2)+m-2 for m=2..6, the local Milnor number m-1, and the
degree-excess identity for the cusp control. I also reran the author's
own `check_genus_drop_budget.sage`: `ALL OK`. Both oracles agree, so the
computational claims backing Theorem E's germ and Theorem B's control are
solid.

**Theorem C's citation use is valid, and actually stronger than its
label.** `CHAU04-T1`'s quoted hypotheses require `gcd(d,e)=1` after
splitting the degrees, which Route 1's coordinate change does not verify
in general. But Route 2 stands alone: since Jac(u,v)=1 identically, f has
no critical (singular) points anywhere, so `CHAU07-LINECOMP`'s
contrapositive already forbids *any* component of A_f from being
isomorphic to the affine line C. A component `pi(Z_i)` parameterized by
`s -> (U(s),V(s))` with `U` constant is exactly such a component (it is a
copy of C via the A^1-normalization of A3), so `U` must be nonconstant;
and any nonconstant polynomial map C -> C is proper (finite morphisms of
affine lines are proper), which is all "u restricted to A_f is proper"
needs. So Theorem C follows from A3 + `CHAU07-LINECOMP` alone, without
needing CHAU04-T1's extra degree hypothesis. This does not change the
CONDITIONAL tag (A3 itself rests on the unreviewed Theorem A, see below),
but it removes one potential dependency gap the author left implicit.

**Corollary D3 (the equivalence that reclassifies the goal) is valid**
given A-D: the forward direction is immediate (an automorphism's first
coordinate has connected fibres, so no drop), and the converse follows
directly from Corollary D2's `sum_c(g-g_c) >= g+1 > 0`, itself a
substitution into the already-checked identity (D5). No circularity: D2
does not use D3.

**Actual-source applicability.** The Section-1 premise (every affine
u-fibre irreducible) is imported from
`research/autonomous-20260922/connection-kaliman-restart/proof.md`, which
carries its own review at `review-astra/review.md`, verdict **PASS** (with
an unrelated conditional suffix about uniform bounds for a different,
existentially-selected direction that this proof does not use). So the
setting is grounded in a real plane Keller pair, not a punctured or
abstract carrier, and the import is not fabricated.

## What I did not independently reconstruct

**Theorem A (A1)-(A3)**, the rational-homology-manifold / vanishing
cohomology argument that Theorems B and D both depend on, is flagged by
the author itself as "standard topology... not re-read in this pass." I
did not reconstruct the Hamm/Artin-vanishing and Poincaré-duality chain
(H^1(Y)=0 for the resolution, the exact sequences pinning down H^1_c(Z)
and the normalization/branch count in A3) at full rigor within this
review's budget. The chain is plausible and internally consistent with
standard normal-surface-singularity theory, and its two explicit controls
(the S'=C*xC* two-axis failure in A1's scope note, and the S'=C^2 minus a
line cusp control for B) behave as claimed, but this is the one
AUTHOR-PROOF result in the chain I am flagging as **not yet
independently verified** — it is the load-bearing foundation for B, D,
and hence for D2/D3.

## Scope of the PASS

Conditional on Theorem A being correct as stated (unreviewed by me),
the argument A-E is internally sound, its literature dependency
(`CHAU07-LINECOMP`) is used correctly (and Theorem C needs strictly less
than its conservative CONDITIONAL tag suggests), the equivalence in D3 is
valid, and the exact-computation claims in B's and E's controls check out
against a second, independent oracle. The goal itself remains OPEN, as
claimed; Section 7's "first gap" is the real remaining obstacle, and I did
not find a shortcut past it.

## Recommendation

1. A dedicated topology-focused review of Theorem A (A1)-(A3) is the
   single highest-value next check — it is unreviewed and everything else
   in this file rests on it.
2. Item 3 in Section 7 (does (B2) + one global fact reprove Orevkov's
   mu=3 theorem) is a cheap, decisive calibration: if the method cannot
   reproduce a *known* classical result, that bounds how much the new
   global lever in item 1/2 can be worth pursuing further.
