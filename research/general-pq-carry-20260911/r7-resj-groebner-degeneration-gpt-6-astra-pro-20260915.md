# R7-8: secondary-order degeneration of the complete residual ideal

Status: OPEN. This is an incremental worker checkpoint, not a promotion.
Branch: worker/r7-resj-groebner-degeneration-gpt-6-astra-pro-20260915.
Base main: 62278980268ee769e6295d32f57037064457132f.

TERMINAL CLAIM: finite colength of I_d for every d>=4, both leading roots,
by a secondary monomial order, or a rigorous obstruction to a precisely
specified broad order mechanism. The stronger statement including d=3 is
false at lambda=-1/4 and is not a target here.
ESTABLISHED: R5 miner sections 1-3,8; R6 miner Lemma 3(a); T9
module-membership sections 2-4. Read active R7 finite-colength branch:
its d=3 classification and d=4 prefix certificate are not duplicated.
FIRST GAP: no recursive description of a full initial ideal is known.
FALSIFIER: a missing original-equation coefficient, failure at either root,
a false leading monomial, or an unaccounted Buchberger overlap.
FORBIDDEN INFERENCES: natural grading as a new degeneration; modular
rank deficiency as a characteristic-zero statement; original-row leading
monomials as the full initial ideal; finite data as induction.
CHECK: independent original-equation oracle and modular order probes;
new checker will be committed at the next mathematical checkpoint.

## First secondary-order discovery (MODULAR, fixed d only)

Over F_30071, d=4, w^2=12, w=14122, lambda=(3+2w)/(12-16d), the complete
ideal R8,...,R12 gives the expected length 66 and top weight 14 for each
of five secondary orders. All orders compare the natural weight (1,2,4)
first, then the indicated key; larger means leading.

| secondary key | minimal pure-power exponents (q1,q2,c) | minimal generators |
|---|---|---|
| reverse lexicographic | (8,6,4) | 20 |
| lexicographic q1>q2>c | (8,7,4) | 23 |
| lexicographic c>q2>q1 | (15,6,2) | 12 |
| total degree, then lex | (8,7,4) | 23 |
| negative total degree, then lex | (15,6,2) | 12 |

The last two 12-generator ideals are DISTINCT despite the same pure powers.
Thus the grading is held fixed while genuinely different secondary cones
appear. In particular, c-priority exposes the known monic quadratic
R_(2d)/eta_d, whereas forward lex/reverse lex can hide it behind c^4.
This is a concrete reason to prioritize block elimination of c.

At d=5, weighted reverse lex gives 81 minimal generators, pure exponents
(10,7,6,5), length 338 and top weight 21, again only modulo this prime at
one embedding (w=3131). No characteristic-zero initial-ideal equality is
inferred from these probes. Predictions were weight preservation,
order-dependent staircases, and the previously recorded finite lengths;
these predictions matched. Original-row leading-ideal and uniform pattern
predictions are being tested, not asserted.

## First gap

The terminal finite-colength theorem is OPEN. Full initial-ideal equality
at arbitrary d requires a new recursive overlap proof. A completed
c-block/module mechanism, rather than natural-weight regrading, is the
next candidate. No fixed-degree Groebner computation is a uniform proof.

## Controls

No free coefficient or discriminant is inverted. Every row R_(2d)..R_(4d-4)
is constructed, and high/low coefficients are checked as zero. The d=3
exception is explicitly excluded only from the stronger origin-only target,
not from Res_j. Neither dashboards nor another worker's files are edited.
No repository-wide gate or independent referee review has been run.
