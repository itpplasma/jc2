# Independent Luna review: FA16 section 1 coordinator combination

23 September 2026. **INDEPENDENT-PASS-WITH-SCOPE** for the numerical
combination in Theorem TD(iv) and Theorem T, conditional on their common
original bb2 chart hypotheses and the cited literature statements. The first
possible in-chart value is \(d=18\), with \(g=9\), \(G=36\), and total-degree
pair \((72,108)\). This is the GGHV22 exceptional pair, not an exclusion or a
realized counterexample. No implication beyond the common chart contract is
reviewed here.

## Frozen/reviewed inputs

- Requested base: `0e45682c7cd22def94ad3639b283b066cdb3e710`.
- FA16 source: `research/final-assembly-20260921/16-coverage-refresh-20260923-loop1.md`,
  section 1, "Coordinator combination (unreviewed)".
- Theorem TD: `research/coord-20260922/bl1-r8c-b1-valuative-adjacency/proof.md`
  and `review-opus/review.md`.
- Theorem T and its C_cop foundation:
  `research/coord-20260922/bb7-c3-faber-prime-degree/proof.md` and
  `review-luna/review.md`.
- Degree-filter adapters and reviews:
  `research/autonomous-20260923/d8-g16-gghv-bound-low/{proof.md,review-luna/review.md}`
  and `research/autonomous-20260923/d8-g17-prime-gcd-source-low/{proof.md,review-luna/review.md}`.
- Chart transfer: `research/connector-20260923/row8c-pole-degree-transfer/proof.md`;
  chart-conditioned two-output box: its `two-output-extension.md` and
  `review-luna/two-output-review.md`.
- Literature statements: `docs/literature-statements.yaml`, entries
  `GGHV22-125` and `ABH94-T36`; primary-source scope and applications were
  independently checked in the two adapters above. The full published proofs
  of those literature results were not re-audited.

The fresh reconstruction below was made from those source proofs and reviews,
not from FA16's arithmetic summary. Existing scoped reviews are preserved; this
review concerns only the new combination.

## Reconstruction and hypothesis match

Work in the same global polynomial source ring \(\mathbb C[f,u]\), and let
\(Q^\sim=Q-E(P)\) be the least-\(u\)-degree mate used by Theorem T. TD(iv)
states, at its chart scope,

\[
 d=\deg_u P=2h,\qquad \deg_u Q=3h.
\]

Since \(d\nmid 3h\), no polynomial target shear in \(P\) can lower the
leading \(u\)-degree of \(Q\): every nonconstant leading \(u\)-degree of
\(E(P)\) is a positive multiple of \(2h\), and the degree \(3h\) is not
such a multiple. Thus \(Q^\sim=Q\) at the level of its leading term and
\(n=\deg_u Q^\sim=3h\). Consequently Theorem T's parameters are
\[
 g=\gcd(d,n)=h,\qquad r=d/g=2,\qquad s=n/g=3.
\]
Theorem T's same-coordinate similarity identities give
\[
 \deg P=2G,\qquad \deg Q^\sim=3G,
 \qquad G=\gcd(\deg P,\deg Q^\sim),
\]
where these are ordinary total degrees in \((f,u)\), not local or weighted
degrees.

The contracts do coincide on their overlap. TD(iv)'s independent extra
conditions are the valuation identity \(v_{E2}=-\deg_u\) and the reviewed
two-output box. Theorem T needs the exact original bb2 plane chart with E1
pole \(p_1=2\), the reviewed same-coordinate pole-degree transfer, and the
quoted Heitmann bound. In this row-8c chart the E1 pole is 2, and the same
global coordinates \((f,u)\) realize both \(v_{E2}=-\deg_u\) and the
ordinary-degree transfer. These are simultaneous hypotheses on one marked
source chart, not incompatible coordinate choices. TD also imports the
reviewed two-output box to state its sharper \(h_N\ge59\) consequence; that
box is not needed for the \(d\ge18\) arithmetic once the common chart
contract is imposed.

The mate orientation is also consistent: Theorem T reduces the second output
by a target shear; because TD forces \(\deg_u Q=3h\), while every nonzero
leading degree of \(E(P)\) is divisible by \(2h\), the leading term and
degree of that reduced mate remain \(3h\). Both total degrees are measured
after this shear in the same polynomial coordinates. Applying GGHV22 or ABH94
to \((P,Q^\sim)\) is legitimate: \((P,Q^\sim)\) is still a Keller pair,
and the polynomial target shear preserves invertibility. If it were
invertible, the original pair would be invertible as well.

## Degree filters and arithmetic

Theorem T supplies \(16\le G\le4g+1=2d+1\). Heitmann is being used only
for this per-pair lower bound. GGHV22 Theorem 2.1 says that a plane
counterexample with maximum ordinary total degree below 125 can occur only at
ordered pairs \((72,108)\) or \((108,72)\). Here the pair is \((2G,3G)\),
so for \(3G<125\), equivalently \(G\le41\), every value is excluded
except \(G=36\), which gives precisely \((72,108)\). No use is made of the
GGHV result outside its strict cutoff or against its exception.

For any remaining \(G\ge42\), ABH94 Theorem 3.6 applies whenever \(G\) is
prime:  \(2G\nmid3G\) and \(3G\nmid2G\), and their gcd is the prime \(G\),
forbidden by that theorem. Therefore the values left by these filters are
\(G=36\), or composite \(G\ge42\). In the exceptional case, T's upper bound
gives \(36\le2d+1\), hence \(d\ge18\). In the other cases, \(G\ge42\)
gives \(d\ge21\), and TD requires \(d=2h\), so \(d\ge22\). Thus the
smallest possible \(d\) is 18. At \(d=18\), TD has \(h=g=9\), so T's
upper bound forces \(G\le37\); the GGHV/ABH filters leave only \(G=36\).
The total degrees are then \((72,108)\), and the \(u\)-degrees are
\((18,27)\).

The d=8 cross-check is consistent: TD forces \(n=12\), hence \(s=3\),
whereas the reviewed refinement of T requires odd \(s\ge9\) in its only
remaining G=16 branch. The G=17 branch is separately eliminated by the
reviewed ABH94 adapter (with its s=1 case handled by C_cop). The d=8
comparison does not extend the combination beyond the stated chart.

## Controls, scope, and verdict

The closest numerical control is the retained GGHV exceptional pair
\((72,108)\): it survives and must not be labeled impossible. The reviewed
three-dimensional Keller control in `docs/control-normalization.md` is not an
input to this argument; GGHV22 and ABH94 concern plane polynomial pairs, and
the Theorem T/TD steps use an original two-variable chart. No dimension-free
step is asserted.

**First bad bridge:** none found in the stated combination. The chart match,
reduced-mate orientation, ordinary total-degree application, and integer
arithmetic all check out. The verdict is conditional on a Keller pair
actually supplying the common bb2 chart contracts; it does not establish that
all residual row-8c pairs supply them. The surviving \((72,108)\) cell is
open, and no counterexample is claimed to exist.
