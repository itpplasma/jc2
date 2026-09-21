# Reducible unibranch saturation from the original-source Euler ledger

21 September 2026. AUTHOR candidate; independent review required.
Mode: DISCOVER. Consumer: reducible nongraph/source-action frontier.

## Theorem

Let `F:A2->A2` be a Keller map of generic degree `mu>1`. Suppose its
COMPLETE reduced nonproper divisor

    D=C_1 union ... union C_h

has irreducible components whose normalizations are all `A1`. If `y0` is a
point at which the TOTAL divisor `D` has exactly one analytic branch, then
the actual source fibre `F^{-1}(y0)` is nonempty. Consequently the image of
the actual local complement group at `y0` cannot act transitively on the
`mu` sheets.

This extends C/251 from an irreducible divisor to arbitrary `h`. It does not
say that a branch-unibranch point remains unibranch after other components
are added.

## Proof

Choose a finite subset `S` OF `D` containing every singular point of `D`,
every intersection of distinct components, `y0`, and any further smooth
points OF `D` needed by the reviewed C31 stratification. No off-divisor
target point is included. For `y in S` let `b_y` be the
total number of analytic branches of `D` at `y`, and let `n_y` be the number
of actual source points over `y`. Let `b_(i,y)` be the number of branches of
`C_i` at `y`. On the connected smooth stratum of `C_i`, let `d_i` be the
actual retained degree. Then `0<=d_i<=mu`.

The normalization formula gives

    chi(D)=sum_i [1-sum_y b_(i,y)] + |S|
          =h-sum_y(b_y-1),

and hence

    chi(A2-D)=1-h+sum_y(b_y-1).                     (1)

At `y`, enumerate all incident analytic branches by `j`; the retained set
of a branch lying on `C_i` has size `d_i`. The reviewed C126 actual-boundary
interface says the complements of these retained sets are pairwise
disjoint. Every actual source point over `y` gives a distinct etale local
sheet retained by every incident branch. Therefore

    n_y <= |intersection_j R_(y,j)|
        = sum_j d_(i(j))-(b_y-1)mu.                 (2)

Only this upper bound is used.

Stratifying the ORIGINAL source and applying C31 gives

    1 = mu chi(A2-D)
        +sum_i d_i [1-sum_y b_(i,y)] +sum_y n_y
      = mu(1-h)+sum_i d_i
        +sum_y [n_y-sum_j d_(i(j))+(b_y-1)mu].      (3)

Every bracket is nonpositive by (2). At `y0`, the total divisor is
unibranch, so it lies on one component, say `C_i0`, and its bracket is
`n_y0-d_i0`. Retaining this bracket and discarding all other nonpositive
ones yields

    1 <= mu(1-h)+sum_i d_i+n_y0-d_i0
      = n_y0 + sum_(i != i0) d_i-mu(h-1)
      <= n_y0.                                      (4)

Thus `n_y0>=1`. An actual source point supplies an etale local section and
therefore a sheet fixed by the whole local complement group. A transitive
action on more than one sheet has no global fixed sheet, proving the final
assertion.

## Useful corollary and exact boundary

If a total-unibranch point has local complement image surjecting onto the
global complement group, the complete divisor cannot occur for `mu>1`.
In particular, the pure-power argument of C/251 applies unchanged to a
component inside a reducible divisor PROVIDED its totally ramified value is
not met by another component and its local puncture group generates the
complement of the ENTIRE union. Neither proviso is automatic; no component-
wise exclusion is claimed.

The theorem is conditional on the same actual finite-normalization,
no-isolated-omission and missing-branch separation interfaces as C/251. It
does not construct a source from abstract labels and does not close general
reducible nongraph geometry or JC2.
