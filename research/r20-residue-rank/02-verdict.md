# R20: verdict

EXACT-COMPUTATION-SCOPED. No JC2 claim, no universal claim. Do not
extrapolate beyond the three listed parameter points and the listed `M`
ranges.

## Saturates -- the idea, as posed, is dead

**The homogeneous rank saturates at 0, immediately, at every tested `M`, at
every tested `(u,v,r,s)`, and strictly below the column count every time**
(0 vs. 27, 69, 44 columns respectively). It does not climb toward the
column count as `M` grows, and by the proof in `00-setup.md` section 4 it
provably cannot: the homogeneous entry `Lambda_gamma(h(P)*J(P,x^a y^b))` is
an algebraic identity, forced to 0 for every weight, every branch, every
monomial, every polynomial `P` whatsoever -- not a fact that depends on the
RNS parameters or that could turn out differently at other parameter
points. The full-rectangle computational check (0 nonzero entries out of
270+690+440=1400 entries tested) confirms the theorem rather than probing
for an exception.

**Consequently the "native weighted annihilator" family, built the way the
task specified (columns = candidate mate monomials, rows = `(gamma,h)`
pairs), supplies exactly zero linear constraints on which RNS-rectangle
coefficients a Keller mate could have.** Every candidate `Q` lies in every
one of these "kernels" trivially; the family cannot distinguish a genuine
mate's coefficients from any other polynomial's. This is a valid and
useful negative result: it rules out turning `(*)` into a rank-growth /
overdetermination argument over the mate's own coefficients, at least via
this direct construction.

## What the family is actually good for

The family is not vacuous overall -- it just carries its content
elsewhere. The **scalar, mate-independent** sequence `Lambda_gamma(P^m)`
(no dependence on `s`, on the RNS rectangle, or on any candidate `V` at
all) is a genuine necessary-condition oracle: if it is ever nonzero for
some `m`, no polynomial `Q` of *any* degree can satisfy `J(P,Q)=kappa`
(kappa nonzero) with that branch's residue nonvanishing, by the same
identity applied to the hypothetical genuine mate. This is exactly the
mechanism the referee's own discriminating check already uses (`Lambda(1)=0`
but `Lambda(P^7)=-7` for their `x^4y^6+x-y` example). The rank-table
"augmented rank" column records exactly this: it jumps from 0 to 1 (system
newly inconsistent, candidate excluded) at the first nonzero `Lambda(P^m)`,
independent of how many mate monomials are available.

Observed (all EXACT-COMPUTATION-SCOPED to the 3 tested points, `U=x-y`,
`M<=10`):

| point (u,v;r,s) | y-steep first exclusion m | x-steep first exclusion (m<=10) |
|---|---|---|
| (1,2;2,3) | 3 | none found |
| (2,3;2,3) [referee's example] | 7 (matches published `-7`) | none found |
| (1,2;3,4) | 6 | none found |

The x-steep branch shows no obstruction within the tested range at any of
the three points (also checked to `m=20` for these points during
development, still all zero -- not re-asserted in the shipped checker,
which is scoped to `M<=10`). Whether it is genuinely always zero on this
branch, or only zero up to some larger `m`, is open and not addressed here.

## Mandatory controls

Both passed (`verification.json`, `checks: 13/13`, `status: PASS`):

- Identity map `P=x,Q=y`: `J(x,y)=1` exactly, and every
  `Lambda_gamma(P^m)` on the line fibre is identically 0 for `m=0..3` --
  the construction does not spuriously flag a genuinely solvable pair as
  excluded.
- Steep-branch reproduction: the general branch solver, specialized to
  `(u,v,r)=(2,3,2)`, reproduces the referee's published
  `Lambda(1)=0`, `Lambda(P^7)=-7` exactly.

## Stability of the pattern across the three points

Stable in the one respect that matters for the task's question: **rank
saturates at 0 below column count at every point, immediately, for a
structural (proved) reason rather than an empirical one.** The *value* of
"where the scalar sequence first turns nonzero" is not stable (`m=3,7,6` on
the y-steep branch) and is not claimed to follow any pattern beyond these
three exact computations -- no formula for the first-exclusion index in
terms of `(u,v,r)` is proposed or fit here.

## Bottom line

Do not pursue "rank of the annihilator family vs. RNS column count" as an
overdetermination route: it is provably flat at rank 0 forever, for every
`P`, not only the tested ones. If a residue-based exclusion route is to be
pursued further, it should target the scalar `Lambda_gamma(P^m)` sequence
directly (as the referee's own discriminating check already does), not a
mate-coefficient rank count.
