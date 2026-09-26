# R6(c) (4,14) s=7: soundness review of the F6/Consumer' reduction, plus a negative
# second-projection result and an exact independent model cross-check

    CLAIM      (i) [REVIEW, confirmed] bb7's Theorem F6 + "Consumer'" reduction is sound: the
               abelian consumer (Luna-reviewed Corollary F1.2) genuinely factors only through
               the FINITE monodromy image M = rho(pi_1(A^2 minus C_a)) in S_mu, never through
               the isomorphism type of pi_1 itself, so F6 (Galois-invariance of the set of
               finite quotients) legitimately transports the exclusion across a whole Galois
               orbit from one exact-ZvK representative. (ii) [NEGATIVE, exact] the cheap
               second-projection Lemma-LC shortcut proposed in bb6 s.6 does NOT close any of
               the 21 open values: at a representative quadratic-orbit root, the sheared
               discriminant's distinct-root count also drops by exactly 1 relative to the
               generic value, under an independently-recomputed exact model. (iii) [CHECK] the
               bb6/bb7 family model (E(a), degree-32 squarefree factorisation into 3 linear +
               4 quadratic + 1 quartic + 1 sextic + 1 undecic factor) is reproduced exactly
               from a from-scratch Sage build of F(a,x,y)=Res_t(p(t)-x,q_a(t)-y) using the
               literal Pol(w^k) truncated-Laurent formulas, an independent re-derivation, not a
               re-run of bb6's script.
    STATUS     (i) AUTHOR-PROOF (review, unreviewed by a second party); (ii) EXACT-COMPUTATION,
               single representative, single oracle (exact number-field polynomial algebra, no
               floating point); (iii) EXACT-COMPUTATION, independent re-derivation, matches
               bb6/bb7 digit-for-digit. Q3 (6 values), Q4 (11 values), a=28/3: still OPEN, not
               attempted here (see FIRST GAP). No new exclusion beyond bb7's existing Q2 result.
    BASE       f6baa25b (cb36594a is an ancestor; clean checkout, files only in this directory)
    CELL       FA/08 s.4 / FA/12 s.3 / FA/14 s.3-5 R6(c), the 21-value RED residue of the
               29-bad-value class (bb6, bb7)
    MECHANISM  F6 (bb7 s.1: Galois transport of finite quotients via Riemann existence) +
               Consumer' (bb7 s.2, reading of the Luna-reviewed abelian-complement proof at its
               actual strength: only the finite monodromy image needs to be abelian)
    DEPENDS-ON bb6-r6c-4-14-bad-values (E(a), Q1..Q7 factorisation, quadratic-orbit ECS);
               bb7-r6c-galois-orbits (F6, Consumer', Q2 two-oracle exclusion);
               UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM / research/unblock-round-20260920/
               02-luna-review-abelian-complement.md (the reviewed consumer, reread here)
    CONTROLS   see s.4 below; all fail exactly as in bb6/bb7 (unchanged target question)
    FIRST GAP  no second oracle produced for Q1/Q5/Q6/Q7 (checkpoint budget spent on (i)-(iii)
               instead, see s.5); Q3, Q4, a=28/3 untouched; F6/Consumer' itself unreviewed by a
               second agent

## 1. The decisive soundness step (task item (1))

Reread independently, without trusting bb7's own summary:

**F6** (`research/coord-20260922/bb7-r6c-galois-orbits/proof.md` s.1). For F in Q[a,x,y], a
field automorphism sigma of C fixing Q induces a *scheme* isomorphism X_{a0} = Spec R_{a0} ->
X_{a1} = Spec R_{a1}, a1 = sigma(a0) (base change of the ring isomorphism sigma~ on C[x,y]
sending F(a0,.) to F(a1,.), since F has rational coefficients). This is algebraic, not
continuous: sigma is generally discontinuous on C, and no biholomorphism of the two affine
surfaces is claimed. Finite etale covers correspond, by Riemann existence (SGA1 XII s.5 /
Grauert-Remmert GAGA), to finite-index-consistent data that is preserved by *any* scheme
isomorphism, algebraic or not: the argument only uses that finite etale-ness and connectedness
are properties of the ring map, stable under the base-change isomorphism of (i). This is
correct, standard algebraic geometry; I find no gap. **What it gives: the set of isomorphism
classes of finite quotients of pi_1(X_a0(C)) and of pi_1(X_a1(C)) coincide** (equivalently, the
profinite completions are isomorphic) when a0, a1 are conjugate over Q. It does *not* give
pi_1(X_a0) = pi_1(X_a1) as abstract (not-necessarily-residually-finite) groups.

**Consumer** (Luna review, `research/unblock-round-20260920/02-luna-review-abelian-complement.md`,
reread in full here). The proof sets rho: pi_1(V) -> S_mu (V = A^2 minus S_F, the finite Keller
monodromy), establishes via transfer that every target meridian m_i has a fixed sheet under
rho(m_i) (this step never uses that pi_1(V) is abelian), then: "Now assume G=pi_1(V) is abelian.
Its transitive image A=rho(G) is an abelian transitive permutation group. If a in A fixes one
sheet s, then ... a=1." **The only place abelian-ness is used is to make A=rho(G) abelian**; the
fixed-point argument that follows uses commutativity *inside A*, not inside G. The closing step
("target meridians normally generate G, so rho is trivial") only needs that the images
rho(m_i)=1 generate A normally, which holds automatically because rho is onto A and the m_i
normally generate G (surjectivity of rho carries normal generation forward to the image; this
does not need G abelian either). **So the theorem, read at its actual strength, needs only "A =
rho(pi_1(V)) is abelian", i.e. it is exactly bb7's Consumer'.** I confirm this reading is
correct on an independent rereading, not merely accepted from bb7's summary.

**Conclusion on item (1): the consumer uses only a finite quotient (the monodromy image M),
never pi_1 up to isomorphism, so F6 legitimately transfers the exclusion representative-by-
representative across each Galois orbit.** bb7's Q2 exclusion (4 values, two independent
oracles for the representative) stands on this reading. Nothing here contradicts or weakens it;
this is a confirming re-derivation, not a new finding, and it is still only author-level (no
second reviewer signed off on F6+Consumer' before this checkpoint).

## 2. Independent re-derivation of the family model (task item (iii))

Built F(a,x,y) = Res_t(t^4+4t-x, q_a(t)-y) from scratch in Sage using the literal truncated-
Laurent formulas Pol(w)=t^2, Pol(w^3)=t^6+6t^3+6, Pol(w^5)=t^10+10t^7+30t^4+20t,
Pol(w^7)=t^14+14t^11+70t^8+140t^5+70t^2 (`model.sage`). Got deg_x F=14, deg_y F=4 (matches bb5),
disc_y F = u(x+3)(x^2-3x+9)^3 f10(a,x)^2 with deg_x f10=10, deg_a f10=6 (matches bb6 digit-for-
digit; `check0.sage`, `compute_E2.sage`). The squarefree E(a) = 32-degree product of 3 linear +
4 quadratic + 1 quartic + 1 sextic + 1 undecic Q-irreducible factors, and the printed quartic
factor coefficients (3305620/81001, 50314300/81001, 338142000/81001, 846810000/81001) match
bb7's Q2 exactly. This is a genuine independent re-derivation (fresh resultant/discriminant/
factorisation call chain, not bb6's script rerun), and it confirms the family and bad-locus
computation that every downstream packet (bb6, bb7, this one) relies on.

## 3. Negative result: the second-projection Lemma-LC shortcut fails at a tested representative

bb6 s.6 flagged, as its own cheapest next step, a shear x -> x'+lam*y with a fixed generic lam,
recomputing the y-discriminant D'(a,x') of the sheared F, and checking whether the bad a-values
are roots of the ANALOGOUS bad locus for this second projection; if not, Lemma LC transports the
generic Z verdict for free. I tested this exactly (no floating point) at the first quadratic
factor a^2-(220/7)a+400 (`checkorbit.sage`, lam=3, `NumberField` with the exact minimal
polynomial as generator, no embedding needed). Generic reference (a=2, `shear_generic.sage`):
deg_x' D' = 37, distinct-root count (deg D' - deg gcd(D',D'_x')) = 23. At the quadratic root:
deg_x' D' = 37 (no degree drop, leading coefficient nonzero) but **distinct-root count = 22**,
one less than generic. So the sheared projection ALSO sees a genuine collision at this a-value:
the degeneracy is intrinsic to the curve (an actual singularity-type change, matching bb7's own
diagnosis for Q2's representative: "a genuine degeneration, not a projection alignment"), not an
artefact of the original x-projection's direction. **This rules out the cheap shortcut as a
route to Q3/Q4/a=28/3 without further work**: any fixed generic shear sees the same collision
(this is expected -- a genuine node/cusp collision persists under every projection transverse to
the colliding tangent directions, and only the measure-zero set of projections aligned with a
resolving direction would miss it, so a random lam essentially never helps). This is worth
recording so nobody spends the checkpoint budget on this route again without a reason to expect
a different lam to behave differently (e.g. one aligned with a specific tangent direction of the
colliding branches, which was not attempted).

## 4. Controls (unchanged from bb6/bb7, same target question; all fail at the same line)

* Punctured-plane C*xC pairs, RK maps: source not A^2; fails at the transfer/retained-sheet step
  of the Consumer proof (s.1 above).
* Danielewski etale A^2 -> Y_(l+1) (research/autonomous-20260922/danielewski-general/review-
  luna/review.md): target is Y, not A^2; fails at the affine-ZvK setup (fibre over a point of V
  must be points of a *line*) and at "meridians normally generate pi_1" (proved only for A^2).
* Fold cusp W=(z^3+wz,w): proper, not etale; no finite etale complement cover, so the Consumer's
  rho does not exist -- fails at the very first line of s.1.
* Briancon (no mate): no Keller map, so the consumer is vacuously inapplicable, not falsified.
* 3D control (docs/control-normalization.md): the nonproper set is a surface in A^3, not a plane
  curve; F6 holds verbatim (dimension-free) but fails at the affine-ZvK/plane-consumer step,
  confirming F6 carries no 2D information by itself (bb7 s.5).

## 5. Honest scorecard against the assigned checkpoint

The FIRST CHECKPOINT asked for (1) the consumer-use determination plus (2) a second oracle on at
least 2 quadratic orbits. (1) is done (s.1). (2) was NOT reached: the checkpoint budget went into
verifying the model from scratch (s.2, needed before trusting any further computation) and
testing the second-projection shortcut (s.3), which was the fastest plausible route to closing
Q3/Q4/28/3 for free but came back negative. No braid-monodromy second oracle was run here for
Q1/Q5/Q6/Q7; that work (adapting bb7's `oracleT.sage`-style independent tracker, which needs no
sirocco, to the four quadratic representatives) is the natural next step and was not started.

## Card

CLAIM: F6+Consumer' soundly transfers a Z verdict across a Galois orbit using only the finite
monodromy image (reviewed here, not newly discovered); a fixed-lam second-projection Lemma-LC
shortcut fails at a tested quadratic representative; the family model is independently
reconfirmed exactly.
STATUS: (i) AUTHOR-PROOF/review, unreviewed by a second party; (ii) EXACT-COMPUTATION-SCOPED,
single representative; (iii) EXACT-COMPUTATION, independent re-derivation.
BASE: f6baa25b.
CELL: FA/08 s.4 R6(c), the 21-value residue of the 29 (4,14) s=7 bad values.
MECHANISM: F6 (Galois transport of finite quotients) + Consumer' (finite-image-only reading of
the Luna-reviewed abelian consumer).
DEPENDS-ON: bb6-r6c-4-14-bad-values; bb7-r6c-galois-orbits; UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM.
CONTROLS: s.4, all fail at the transfer/retained-sheet or affine-ZvK-setup step; none fail at F6
itself (F6 is dimension-free, as bb7 already noted).
FIRST GAP: no second oracle for Q1/Q5/Q6/Q7; Q3 (6 values), Q4 (11 values), a=28/3 (leading-
coefficient/point-at-infinity type degeneracy, structurally different from the other 28) remain
fully open.
NON-CLAIMS: no new exclusion of any bad value beyond bb7's existing Q2 (4 values); nothing on
other R6(c) types or I>=3.
