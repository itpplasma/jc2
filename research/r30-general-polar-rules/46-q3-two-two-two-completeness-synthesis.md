# R30 synthesis — conditional completeness of the q=3 [2,2,2] cell

19 September 2026. AUTHOR-PROOF / OPEN; not promoted.

This note assembles only the existing reviewed notes and checkers 13–21 for the
literal q=3 [2,2,2] opposite-face cell. It performs no new elimination.

## Retained hypotheses

Retain the packet-13 hypotheses from research/r24-common-prefix/13-q3-smallest-source-polar-budget.md:
the normalized smallest source cell (u,v;r)=(2,3;2), the literal packet-13
coefficient relations, lambda != 0, the submersion condition
(P_x,P_y)=C[x,y], the finite nonzero face-root/source normalization, and the
fixed 24-unit opposite-face budget. The source/normalization bridge remains an
inherited open dependency.

Write A0=W^2 with W=(u-a)(u-c)(u-d) and
(a-c)(a-d)(c-d) != 0. The local contact I_rho is the order of
G=4 Psi-s Psi_s on the smooth critical graph at a root rho. The notes use

  I_a + I_c + I_d = 24.

All claims below are characteristic-zero and conditional on the packet
reconstruction, reduced compactified fibers, no common polar component, the
submersion hypothesis, root separation, and this 24-unit budget.

## Exhaustive B0 patterns

For B0=0, all three roots are zeros.

For nonzero quadratic B0, the zeros among three distinct roots are exactly:
none, one simple zero, two simple zeros, or one double zero. A nonzero
quadratic cannot vanish at all three distinct roots by the value Vandermonde.
Nonzero linear and constant bands are already included in the none/one-simple
cases. Coincident B0 roots at one packet root are the one-double case.

The root-collision boundaries a=c, a=d, c=d are outside the [2,2,2] cell.
For two simple zeros write the roots as (a,a+h,a+k). The conditions
b h k (h-k) != 0 are the root-separation and nonzero-band conditions.
The additional h=2k locus is legal, not a collision, and is the midpoint
rank-drop stratum. The collapse b=0 is B0=0; lambda=0 is outside the passport.

## Existing contact consequences

At a root where B0(rho) != 0, notes 13–15 give g1=3 B0(rho) != 0,
so I_rho=1. At a B0 zero, the position-honest filter gives contacts
2, 3, or 5, or contact at least 6 after g5=0; g4 is the Euler resonance.

The allocation is therefore:

- B0=0: every branch stops by g2 or g3=lambda, so the sum is at most 9,
  contradicting 24.
- B0 nonzero with no root among a,c,d: all three contacts are 1, so the
  sum is 3, contradicting 24.
- Exactly one simple or one double zero: the other two contacts are 1, so
  the zero contact is at least 22. Notes 16 and 17 give a (4,6) fiber with
  arithmetic genus 15, corner delta 6, at most two components, and
  away-corner capacity 10. The forced local Morse delta is at least
  floor(22/2)=11, a contradiction.
- Exactly two simple zeros: the third contact is 1, so the two zero contacts
  sum to 23. The shared-fiber bridge in notes 17 and 18 excludes contacts
  2, 3, and 5 at either marked root, forcing both contacts to be at least 6
  and forcing g5=0 at both.

The one-zero genus/delta argument covers exactly the simple and double
one-zero cases. Its horizontal pivots are B0'(rho) in the simple case and
D0'(rho) in the double case; it does not assume source translation.

## Two-simple-zero split

Use roots (a,a+h,a+k), with the third root a+k. Its B0 value is
b k (k-h), hence the exact two-zero budget is

  I_a + I_(a+h) = 23.

If h*k*(h-k)*(h-2k) != 0, notes 19 and 20 cover the full absolute-position
generic chart. Their exact characteristic-zero saturation retains the legal
factors, rules out simultaneous g5=g6=0, and leaves only the allocation
(6,17), up to exchange. The reviewed shared-fiber genus/intercomponent
argument then excludes (6,17): the order-17 branch contributes delta 8, the
order-6 branch contributes delta 2 on the same fiber, and the away-corner
capacity is 10.

If h=2k with k != 0, notes 20 and 21 treat the rank-drop chart without
dividing by h-2k or by the absolute position. The augmented J2/J3 minors
force p(p+2)=0 after the legal k-scaling, so both absolute positions are
retained. The exact g5 systems have only the legal survivors
(p,T,t)=(0,-32/3,4) and (-2,32/3,-4). Both marked g6 coefficients are
nonzero, so both contacts are exactly 6, contradicting the required sum 23.
Thus the midpoint chart is covered separately from the generic chart.

## Conditional status and uncovered strata

Subject to packet-13 normalization, literal reconstruction, lambda != 0,
distinct roots, submersion, reduced fibers, and the fixed 24-unit budget, the
none, one-simple, one-double, two-simple generic, and two-simple midpoint
patterns exhaust the legal [2,2,2] B0 allocation. The existing controls
therefore support a conditional exclusion of the entire literal [2,2,2]
cell. This synthesis is AUTHOR-PROOF / OPEN and is not a promoted theorem.

Uncovered or deliberately excluded scope:

- A0 root collisions and the boundary cases h=0, k=0, or h=k.
- Any source not proved to enter the literal packet-13 normalized family,
  especially the source/normalization bridge.
- lambda=0, b=0 as a two-zero parameter, and any failure of submersion or
  reduced-fiber hypotheses.
- Other A0 multiplicity partitions, r>2, the ell=1 passport, the immersed
  g=1 endpoint, and unrestricted JC2.
- No finite-field, generic-dimension, or unreviewed later-contact inference.

## Replayed controls

Without modification, the existing checkers for notes 13–21 all reported their
scoped PASS outputs: the confluent-Hermite/first-contact split, the g1–g4
filter, the g5 strata, the one-zero genus/delta bridge, the two-zero bridge,
the generic g5/g6 saturation, and the midpoint g5/g6 saturation. These replays
verify the finite systems named by the notes; they do not prove the inherited
packet-13 normalization or the unrestricted theorem.
