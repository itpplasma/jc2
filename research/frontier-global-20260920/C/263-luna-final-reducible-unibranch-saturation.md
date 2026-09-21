# Final audit: repaired reducible unibranch saturation

Date: 2026-09-21.  Independent proof-audit; no repository or Git state
changed.

## Verdict

**PASS, scoped to the stated actual-source interfaces.**  The repaired
candidate explicitly takes `S` to be a finite subset of `D`, including only
smooth points of `D` when extra stratification points are needed.  This
removes the sole prior gap in the normalization Euler formula.

Repaired candidate SHA-256:
`0b32b041313445d8b58aa712246340a92b8e6541f75ac563f74878654b0180fd`.

## Rechecked bridges

For each `C_i` normalized by `A1`, deleting the normalization preimages of
`S` gives Euler characteristic `1-sum_y b_(i,y)`.  Since `S` contains every
singular/intersection point, adding the points of `S` once yields

    chi(D)=h-sum_y(b_y-1),
    chi(A2-D)=1-h+sum_y(b_y-1).

This remains correct for several analytic branches belonging to one global
component and for added smooth points of `D` (which contribute one branch and
one normalization preimage).

At each `y`, C126's actual missing-branch separation makes the complements
of the branch-retained sets pairwise disjoint.  Their sizes are the actual
retained degrees `d_(i(j))`, so

    n_y <= |intersection_j R_(y,j)|
        = sum_j d_(i(j))-(b_y-1)mu.

C31's original-source Euler stratification therefore gives exactly the
candidate's equation (3), with every bracket nonpositive.  At a total-
unibranch `y0`, the selected bracket is `n_y0-d_i0`; hence

    1 <= n_y0 + sum_(i != i0)d_i - mu(h-1) <= n_y0,

using `0<=d_i<=mu`.  Thus `n_y0>=1`.  An actual etale source point gives a
sheet fixed by the whole local complement image, so that image cannot act
transitively on `mu>1` sheets.

## Exact scope boundary

The result remains conditional on the actual finite-normalization,
no-isolated-omission, full-SNC/missing-branch-separation, and retained-label
interfaces supplied by C31/C126/C201--202.  Its corollary correctly requires
the local group at the point to surject onto the complement group of the
**entire union** (and no other component to meet the point).  No
componentwise generation, whole-union generation, or general reducible
source exclusion follows without that extra hypothesis.

**FIRST BAD BRIDGE:** none after the explicit `S subset D` repair.
