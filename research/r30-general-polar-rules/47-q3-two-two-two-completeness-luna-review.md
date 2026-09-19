# R30 note 46 — Luna review of conditional q=3 `[2,2,2]` completeness

19 September 2026. `INDEPENDENT-PASS` for the conditional literal-cell
coverage stated in note 46. No repair was needed. The inherited
source/normalization bridge and the full JC2 problem remain open.

## Frozen review inputs

The current base is

```text
95f44de52343a98327cf16e1900edc1c8853fb64
```

The reviewed untracked synthesis has SHA256

```text
77760b3a45443f318e7cb87d42f6a44bf69f290be610994dddcebc0dbcb07900
```

It is not present in the base tree. The exact base-to-worktree patch digest
from
`git diff 95f44de52343a98327cf16e1900edc1c8853fb64 -- research/r30-general-polar-rules/46-q3-two-two-two-completeness-synthesis.md`
(also equal to the explicit `git diff --no-index /dev/null` digest) is

```text
f4b23cb7359a13473d1b6b5a7ae50e22e363c1aa217084a976120c1ea12f78cf
```

The key reviewed candidate/checker digests are:

```text
16 one-zero note/checker: 231f89eaba030bec2364eca18380bd09d87af52d59b7195403a33fb8fc955d6e / 9112f18585612a380c6aa2f19bc7076f9796d25f64008b7c97ae6b9b409e8521
17 two-zero bridge/checker: 68fa7cc4881dc45487b29f1f87bd9baeaac19a3bbe65cb10ee7976e7ffcbe104 / 42b092ec4df278b90966820b92cc5b0b2549fb936a577b7b827d3996f5daa40c
19 generic g5/g6 note/checker: 424e85ec6ed368478e6026663c64aa4e6bff96772a70fca6b0ec3ce3ab1e1072 / b3e81b5f7199919cd3af8081414bc5fb83dc0b3c614056a2393b9c3a61457d92
20 midpoint note/checker: 6d785c38837702316615b18991a4f2b55bc3433f05c7d716152644286e75521c / 3bf091f24f37dd7a32ca9350cdea5ab510995a6754628468f4860df1db17edf2
```

## Verdict

```text
VERDICT: PASS
REVIEWED SCOPE: exhaustive B0 zero-pattern split and conditional coverage of
the literal q=3 [2,2,2] opposite-face cell using the reviewed notes 13–21.
FIRST BAD BRIDGE: none within the retained packet, submersion, budget, and
normalization hypotheses
REPLACEMENT ARGUMENT: none
```

The seven exact checkers named by the retained notes were replayed without
modification:

```text
check_three_root_confluent_hermite.py                 PASS
check_q3_two-two-two_next_contacts.py                PASS
check_q3_two-two-two_g5.py                            PASS
check_q3_two-two-two_one_zero_genus_delta.py         PASS
check_q3_two-two-two_two_zero_genus_g6.py            PASS
check_q3_two-two-two_two_zero_g56_generic.py         PASS, msolve [-1]
check_q3_two-two-two_two_zero_midpoint.py             PASS
```

The generic checker retains
`T*k*(k-1)*(2*k-1)*L` and returns `[-1]`; the midpoint checker retains both
absolute positions and returns the two legal g5 survivors with nonzero g6.

## Exhaustive allocation audit

For three distinct roots, a nonzero quadratic `B0` has exactly one of the
following restrictions on the marked roots: no zero, one simple zero, two
simple zeros, or one double zero. A quadratic cannot vanish at all three
distinct roots by the value Vandermonde determinant. Degree-one and constant
nonzero bands are already contained in the no-zero or one-simple cases, and
a double root at one marked root cannot coexist with another marked zero.
The identically zero band is a separate case. Root collisions are outside
the `[2,2,2]` cell.

The contact consequences are complete at the level used by the synthesis.
When `B0(rho) != 0`, `g1=3*B0(rho)` gives `I_rho=1`. When `B0=0`, the
position-honest filter gives only `I=2,3,5`, or `I>=6` after `g5=0`; `g4=0`
is the Euler resonance. If `B0` is identically zero, `D0=lambda` and
`g3=lambda`, so every branch has contact at most three and the total is at
most nine, below 24.

With no zero, the total contact is three. With exactly one simple or one
double zero, the zero branch has contact at least 22 because the other two
branches contribute one each. The reviewed one-zero genus/delta bridge has
away-corner capacity 10 and gives delta at least 11, so both one-zero cases
are excluded; its horizontal pivots are retained separately for simple and
double zeros.

With two simple zeros, the third branch contributes one, hence the two zero
contacts sum to 23. The reviewed shared-fiber bridge excludes contacts 2, 3,
and 5, so both contacts are at least six and both g5 equations are necessary.
This leaves exactly the two position strata used in note 46:

```text
generic:  h*k*(h-k)*(h-2*k) != 0,
midpoint: h=2*k, with k != 0.
```

The generic exact characteristic-zero saturation rules out simultaneous
`g5=g6=0` at both zeros. Since the sum is 23 and each contact is at least
six, at least one g6 is nonzero, so one contact is exactly six and the other
is exactly 17. The reviewed genus/intercomponent argument excludes `(6,17)`:
the high branch has delta 8, while the other branch contributes delta 2 (or
delta 3 if the critical values agree), against capacity 10. Its two-component
intersection count leaves no place for the required remaining intersections.

At the midpoint, the augmented lower-contact minors force `p(p+2)=0`
without dividing by `p`, `p+2`, or `h-2k`. Both positions are retained. The
exact g5 systems have only the legal survivors
`(p,T,t)=(0,-32/3,4)` and `(-2,32/3,-4)` after excluding `T=0` and leakage
zeros. Every survivor has both g6 coefficients nonzero, so its contacts sum
to 12, contradicting the required 23. Thus the midpoint chart is covered
without borrowing the generic pivot.

## Scope and conditional suffix

```text
CONDITIONAL SUFFIX THAT SURVIVES: under the literal packet-13 reconstruction,
finite nonzero face-root normalization, lambda != 0, distinct roots,
submersion/reduced fibers, and the fixed 24-unit budget, the B0 pattern split
and the generic/midpoint two-zero closures cover the entire [2,2,2] cell.
UNNECESSARY DEPENDENCIES: none for the finite allocation split; the exact
generic and midpoint checkers are the necessary algebraic consumers.
NON-CLAIMS: no proof that every RNS source enters the retained packet or
normalization, no root-collision/boundary closure, no lambda=0 or b=0
survivor, no other A0 partition, r>2 or ell=1 passport, no immersed g=1
endpoint, no finite-field or generic-dimension inference, and no unrestricted
JC2 conclusion.
REOPENING CONDITION: reopen if a nonzero B0 pattern outside the quadratic
root split appears, if a legal generic/midpoint saturation survivor appears,
if a one-zero horizontal pivot fails, or if the inherited normalization,
reduced-fiber, or 24-unit hypotheses are not established.
```
